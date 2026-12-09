'use client';

import { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { MessageSquare, X, Send, Sparkles, Loader2, Trash2 } from 'lucide-react';
import { cn } from '@/lib/utils';
import { chatService } from '@/services/chatService';

export default function ChatWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([
    { role: 'assistant', content: 'Greetings. I am Aria, your luxury real estate advisor. How may I assist your property search today?' }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string>('');
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Initialize session ID from localStorage or create new one
    let id = localStorage.getItem('chat_session_id');
    if (!id) {
      id = crypto.randomUUID();
      localStorage.setItem('chat_session_id', id);
    }
    setSessionId(id);
  }, []);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages, isOpen, isLoading]);

  // Listen for custom event to open from other components
  useEffect(() => {
    const handleOpen = () => setIsOpen(true);
    window.addEventListener('open-chat', handleOpen);
    return () => window.removeEventListener('open-chat', handleOpen);
  }, []);

  const handleSend = async () => {
    if (!input.trim() || isLoading) return;
    
    const userMessage = input.trim();
    setMessages(prev => [...prev, { role: 'user', content: userMessage }]);
    setInput('');
    setIsLoading(true);
    
    try {
      const response = await chatService.sendMessage({
        message: userMessage,
        session_id: sessionId,
        referrer: window.location.pathname
      });

      setMessages(prev => [...prev, { 
        role: 'assistant', 
        content: response.reply
      }]);
    } catch (error) {
      console.error('Chat error:', error);
      setMessages(prev => [...prev, { 
        role: 'assistant', 
        content: "I apologize, but I'm having trouble connecting to my intelligence core. Please try again in a moment." 
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleClear = async () => {
    if (window.confirm('Are you sure you want to clear this conversation?')) {
      try {
        if (sessionId) {
          await chatService.clearSession(sessionId);
        }
      } catch (error) {
        console.error('Failed to clear session on backend:', error);
      }
      
      const newId = crypto.randomUUID();
      setSessionId(newId);
      localStorage.setItem('chat_session_id', newId);
      setMessages([
        { role: 'assistant', content: 'Greetings. I am Aria, your luxury real estate advisor. How may I assist your property search today?' }
      ]);
    }
  };

  return (
    <>
      {/* Trigger Button */}
      <motion.button
        onClick={() => setIsOpen(true)}
        className={cn(
          "fixed bottom-8 right-8 w-16 h-16 rounded-full bg-gold shadow-[0_0_20px_rgba(201,169,110,0.5)] flex items-center justify-center text-dark z-[60] group",
          isOpen && "hidden"
        )}
        initial={{ scale: 0 }}
        animate={{ scale: 1 }}
        whileHover={{ scale: 1.1 }}
      >
        <MessageSquare className="w-7 h-7" />
        <span className="absolute -top-2 -right-2 w-5 h-5 bg-white rounded-full flex items-center justify-center text-[10px] font-bold">1</span>
      </motion.button>

      {/* Chat Window */}
      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0, y: 100, scale: 0.9 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 100, scale: 0.9 }}
            className="fixed bottom-8 right-8 w-[90vw] md:w-[400px] h-[80vh] md:h-[600px] luxury-glass rounded-3xl border border-gold/30 z-[60] shadow-2xl flex flex-col overflow-hidden"
          >
            {/* Header */}
            <div className="p-6 border-b border-gold/10 flex items-center justify-between bg-gold/5">
              <div className="flex items-center gap-4">
                <div className="w-10 h-10 rounded-full border border-gold flex items-center justify-center bg-dark">
                  <span className="text-gold font-bold">A</span>
                </div>
                <div>
                  <h4 className="text-white font-medium text-sm">Aria Assistant</h4>
                  <div className="flex items-center gap-1.5">
                    <div className="w-1.5 h-1.5 rounded-full bg-green-500 animate-pulse" />
                    <span className="text-[10px] text-muted uppercase tracking-widest">Active Now</span>
                  </div>
                </div>
              </div>
              <div className="flex items-center gap-2">
                <button 
                  onClick={handleClear} 
                  className="text-muted hover:text-red-400 transition-colors p-1"
                  title="Clear Conversation"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
                <button onClick={() => setIsOpen(false)} className="text-muted hover:text-gold transition-colors p-1">
                  <X className="w-5 h-5" />
                </button>
              </div>
            </div>

            {/* Messages */}
            <div ref={scrollRef} className="flex-1 overflow-y-auto p-6 space-y-6 scrollbar-thin scrollbar-thumb-gold/20">
              {messages.map((msg, i) => (
                <div key={i} className={cn(
                  "flex flex-col max-w-[85%]",
                  msg.role === 'user' ? "ml-auto items-end" : "items-start"
                )}>
                  <div className={cn(
                    "p-4 rounded-2xl text-sm leading-relaxed",
                    msg.role === 'user' 
                      ? "bg-gold text-dark font-medium rounded-tr-none" 
                      : "bg-dark2 border border-gold/10 text-cream rounded-tl-none"
                  )}>
                    {msg.content}
                  </div>
                  <span className="text-[10px] text-muted mt-1 uppercase tracking-tighter">
                    {msg.role === 'user' ? 'You' : 'Aria'} • Just now
                  </span>
                </div>
              ))}
              {isLoading && (
                <div className="flex items-start max-w-[85%]">
                  <div className="bg-dark2 border border-gold/10 text-cream p-4 rounded-2xl rounded-tl-none">
                    <Loader2 className="w-4 h-4 animate-spin text-gold" />
                  </div>
                </div>
              )}
            </div>

            {/* Input */}
            <div className="p-4 border-t border-gold/10 bg-dark/40">
              <div className="relative">
                <input
                  type="text"
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                  placeholder="Inquire about property..."
                  disabled={isLoading}
                  className="w-full bg-dark2 border border-gold/20 rounded-xl py-4 pl-6 pr-14 text-cream text-sm focus:border-gold outline-none transition-all disabled:opacity-50"
                />
                <button 
                  onClick={handleSend}
                  disabled={isLoading}
                  className="absolute right-2 top-2 w-10 h-10 bg-gold rounded-lg flex items-center justify-center text-dark hover:bg-white transition-colors disabled:bg-muted"
                >
                  {isLoading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Send className="w-4 h-4" />}
                </button>
              </div>
              <p className="text-center text-[9px] text-muted mt-3 uppercase tracking-widest flex items-center justify-center gap-1">
                <Sparkles className="w-2.5 h-2.5 text-gold" />
                Powered by LuxeHomes Intelligence
              </p>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}
