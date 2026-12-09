'use client';

import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Mic, X, Volume2, Sparkles } from 'lucide-react';
import { cn } from '@/lib/utils';

export default function VoiceWidget({ isOpen, onClose }: { isOpen: boolean; onClose: () => void }) {
  const [isListening, setIsListening] = useState(false);
  const [transcript, setTranscript] = useState('');

  useEffect(() => {
    if (isOpen) {
      setIsListening(true);
      setTimeout(() => {
        setTranscript("Searching for beachfront villas in Malibu...");
        setTimeout(() => setIsListening(false), 2000);
      }, 1500);
    } else {
      setIsListening(false);
      setTranscript('');
    }
  }, [isOpen]);

  return (
    <AnimatePresence>
      {isOpen && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 bg-dark/95 backdrop-blur-xl z-[100] flex flex-col items-center justify-center p-6"
        >
          <button 
            onClick={onClose}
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
                {transcript || (isListening ? "Listening..." : "I'm ready when you are.")}
              </p>
              
              <div className="flex items-center justify-center gap-8">
                <button 
                  onClick={() => setIsListening(!isListening)}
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

            <div className="pt-12 border-t border-gold/10 grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="flex items-center gap-4 text-left p-6 luxury-glass rounded-2xl border border-gold/5">
                <Volume2 className="w-6 h-6 text-gold" />
                <div>
                  <p className="text-gold text-[10px] uppercase font-bold tracking-widest">Suggestion</p>
                  <p className="text-cream text-xs">&quot;Show me penthouses in Manhattan&quot;</p>
                </div>
              </div>
              <div className="flex items-center gap-4 text-left p-6 luxury-glass rounded-2xl border border-gold/5">
                <Sparkles className="w-6 h-6 text-gold" />
                <div>
                  <p className="text-gold text-[10px] uppercase font-bold tracking-widest">Suggestion</p>
                  <p className="text-cream text-xs">&quot;Find estates with a private dock&quot;</p>
                </div>
              </div>
            </div>
          </div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
