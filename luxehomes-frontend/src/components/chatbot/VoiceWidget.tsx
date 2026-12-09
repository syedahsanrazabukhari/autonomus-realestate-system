'use client';

import { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Mic, X, Volume2, Sparkles } from 'lucide-react';
import { cn } from '@/lib/utils';
import { getApiBaseUrl } from '@/services/api';

export default function VoiceWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [isListening, setIsListening] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [status, setStatus] = useState('Tap mic to talk to Aria');
  const wsRef = useRef<WebSocket | null>(null);
  const audioCtxRef = useRef<AudioContext | null>(null);
  const streamRef = useRef<MediaStream | null>(null);
  const processorRef = useRef<ScriptProcessorNode | null>(null);
  const reconnectTimeoutRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const reconnectAttemptsRef = useRef(0);
  const shouldReconnectRef = useRef(false);
  const isStartingRef = useRef(false);

  // Listen for custom event to open from other components
  useEffect(() => {
    const handleOpen = () => setIsOpen(true);
    window.addEventListener('open-voice-assistant', handleOpen);
    return () => {
      window.removeEventListener('open-voice-assistant', handleOpen);
      stopStreaming();
    };
  }, []);

  const startStreaming = async () => {
    if (isStartingRef.current || shouldReconnectRef.current) return;
    isStartingRef.current = true;

    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      streamRef.current = stream;
      
      // Initialize AudioContext for playback and processing
      // We use 24000Hz as it's common for OpenAI Realtime
      const AudioContextConstructor =
        window.AudioContext ||
        (window as Window & { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
      if (!AudioContextConstructor) {
        throw new Error('Audio playback is not supported in this browser.');
      }
      audioCtxRef.current = new AudioContextConstructor({ sampleRate: 24000 });
      
      // Crucial: Resume context on user gesture
      if (audioCtxRef.current.state === 'suspended') {
        await audioCtxRef.current.resume();
      }
      
      const sessionId = crypto.randomUUID();
      const backendUrl = new URL(getApiBaseUrl(), window.location.origin);
      backendUrl.protocol = backendUrl.protocol === 'https:' ? 'wss:' : 'ws:';
      backendUrl.pathname = `${backendUrl.pathname.replace(/\/+$/, '')}/ws/voice/${sessionId}`;
      backendUrl.search = '';
      const wsUrl = backendUrl.toString();
      
      console.log('🎤 Connecting to Voice WebSocket:', wsUrl);
      shouldReconnectRef.current = true;
      setStatus('Connecting to Aria...');
      let receivedChunks = 0;

      const connectWebSocket = () => {
        const socket = new WebSocket(wsUrl);
        socket.binaryType = 'arraybuffer';
        wsRef.current = socket;

        socket.onopen = () => {
          reconnectAttemptsRef.current = 0;
          setIsListening(true);
          setStatus('Aria is online and ready');
          console.log('✅ Voice WebSocket connected');
        };

        socket.onmessage = async (e) => {
          if (e.data instanceof ArrayBuffer) {
            receivedChunks++;
            if (receivedChunks % 10 === 0) {
              console.log(`📥 Received ${receivedChunks} audio chunks from Aria`);
            }

            // Play Aria's voice response (PCM16)
            if (audioCtxRef.current) {
              const float32Data = new Float32Array(e.data.byteLength / 2);
              const int16Data = new Int16Array(e.data);
              for (let i = 0; i < int16Data.length; i++) {
                float32Data[i] = int16Data[i] / 32768.0;
              }

              const buffer = audioCtxRef.current.createBuffer(1, float32Data.length, 24000);
              buffer.getChannelData(0).set(float32Data);
              const source = audioCtxRef.current.createBufferSource();
              source.buffer = buffer;
              source.connect(audioCtxRef.current.destination);
              source.start();

              if (status !== 'Aria is speaking...') {
                setStatus('Aria is speaking...');
              }
            }
          } else {
            const data = JSON.parse(e.data);
            if (data.event === 'lead_captured') {
              setStatus('✓ Details saved!');
              setTranscript("I've captured your details. An agent will contact you soon.");
            } else if (data.event === 'error') {
              setStatus('Error: ' + data.message);
            }
          }
        };

        socket.onclose = (event) => {
          if (wsRef.current !== socket) return;
          wsRef.current = null;
          setIsListening(false);

          if (!shouldReconnectRef.current) return;
          if (event.code === 1011 || reconnectAttemptsRef.current >= 5) {
            stopStreaming();
            setStatus('Voice connection ended. Tap the microphone to reconnect.');
            return;
          }

          const delay = Math.min(1000 * 2 ** reconnectAttemptsRef.current, 30000);
          reconnectAttemptsRef.current++;
          setStatus('Connection interrupted. Reconnecting...');
          reconnectTimeoutRef.current = setTimeout(connectWebSocket, delay);
        };
      };

      connectWebSocket();

      // Capture mic → send PCM16 to backend
      const source = audioCtxRef.current.createMediaStreamSource(stream);
      const processor = audioCtxRef.current.createScriptProcessor(4096, 1, 1);
      processorRef.current = processor;

      processor.onaudioprocess = (e) => {
        if (wsRef.current?.readyState !== WebSocket.OPEN) return;
        const input = e.inputBuffer.getChannelData(0);
        const pcm = new Int16Array(input.length);
        for (let i = 0; i < input.length; i++) {
          // Clamp and convert to PCM16
          pcm[i] = Math.max(-32768, Math.min(32767, input[i] * 32768));
        }
        wsRef.current.send(pcm.buffer);
      };

      source.connect(processor);
      processor.connect(audioCtxRef.current.destination);

    } catch (err) {
      stopStreaming();
      console.error('Failed to start voice assistant:', err);
      setStatus(
        err instanceof Error && err.message.includes('NEXT_PUBLIC_API_URL')
          ? err.message
          : 'Unable to start voice assistant. Check microphone permissions.'
      );
    } finally {
      isStartingRef.current = false;
    }
  };

  const stopStreaming = () => {
    shouldReconnectRef.current = false;
    reconnectAttemptsRef.current = 0;
    if (reconnectTimeoutRef.current) {
      clearTimeout(reconnectTimeoutRef.current);
      reconnectTimeoutRef.current = null;
    }

    const socket = wsRef.current;
    wsRef.current = null;
    socket?.close();
    processorRef.current?.disconnect();
    streamRef.current?.getTracks().forEach(track => track.stop());
    audioCtxRef.current?.close();
    
    wsRef.current = null;
    processorRef.current = null;
    streamRef.current = null;
    audioCtxRef.current = null;
    
    setIsListening(false);
    setStatus('Tap mic to talk to Aria');
  };

  const toggleConnection = () => {
    if (shouldReconnectRef.current || isStartingRef.current) {
      stopStreaming();
    } else {
      startStreaming();
    }
  };

  return (
    <>
      {/* Floating Trigger */}
      {!isOpen && (
        <motion.button
          onClick={() => setIsOpen(true)}
          initial={{ scale: 0 }}
          animate={{ scale: 1 }}
          whileHover={{ scale: 1.1 }}
          className="fixed bottom-28 right-8 w-12 h-12 rounded-full bg-dark2 border border-gold/30 text-gold shadow-xl flex items-center justify-center z-[50] group"
        >
          <Mic className="w-5 h-5 group-hover:scale-110 transition-transform" />
          <div className="absolute -top-1 -right-1 w-2 h-2 bg-gold rounded-full animate-pulse" />
        </motion.button>
      )}

      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 bg-dark/95 backdrop-blur-xl z-[100] flex flex-col items-center justify-center p-6"
          >
            <button 
              onClick={() => { setIsOpen(false); stopStreaming(); }}
              className="absolute top-12 right-12 text-muted hover:text-gold transition-all group"
            >
              <X className="w-10 h-10 group-hover:rotate-90 transition-transform" />
            </button>

            <div className="text-center space-y-12 max-w-2xl">
              <motion.div
                initial={{ scale: 0.9, opacity: 0 }}
                animate={{ scale: 1, opacity: 1 }}
                className="space-y-4"
              >
                <h2 className="text-gold uppercase tracking-[0.4em] text-xs font-bold">Voice Concierge</h2>
                <h3 className="text-4xl md:text-6xl font-heading text-white italic">How can I help you?</h3>
              </motion.div>

              {/* Voice Visualizer */}
              <div className="flex items-center justify-center gap-2 h-32">
                {[...Array(20)].map((_, i) => (
                  <motion.div
                    key={i}
                    animate={{ 
                      height: isListening ? [20, Math.random() * 80 + 20, 20] : 10,
                      opacity: isListening ? 1 : 0.3
                    }}
                    transition={{ 
                      duration: 0.5, 
                      repeat: Infinity, 
                      delay: i * 0.05 
                    }}
                    className="w-1.5 bg-gold rounded-full"
                  />
                ))}
              </div>

              <div className="space-y-6">
                <p className="text-cream text-2xl font-light min-h-[4rem]">
                  {transcript || status}
                </p>
                
                <div className="flex items-center justify-center gap-8">
                  <button 
                    onClick={toggleConnection}
                    className={cn(
                      "w-24 h-24 rounded-full flex items-center justify-center transition-all duration-700 relative",
                      isListening ? "bg-gold text-dark" : "bg-dark2 border border-gold/30 text-gold"
                    )}
                  >
                    <Mic className="w-10 h-10" />
                    {isListening && (
                      <motion.div 
                        layoutId="pulse"
                        className="absolute inset-0 border-2 border-gold rounded-full animate-ping" 
                      />
                    )}
                  </button>
                </div>
              </div>

              <div className="pt-12 border-t border-gold/10 grid grid-cols-1 md:grid-cols-2 gap-6 w-full">
                <div className="flex items-center gap-4 text-left p-6 luxury-glass rounded-2xl border border-gold/5">
                  <Volume2 className="w-6 h-6 text-gold" />
                  <div>
                    <p className="text-gold text-[10px] uppercase font-bold tracking-widest">Suggestion</p>
                    <p className="text-cream text-xs">&quot;Show me penthouses in Clifton&quot;</p>
                  </div>
                </div>
                <div className="flex items-center gap-4 text-left p-6 luxury-glass rounded-2xl border border-gold/5">
                  <Sparkles className="w-6 h-6 text-gold" />
                  <div>
                    <p className="text-gold text-[10px] uppercase font-bold tracking-widest">Suggestion</p>
                    <p className="text-cream text-xs">&quot;Find houses in DHA with a pool&quot;</p>
                  </div>
                </div>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}
