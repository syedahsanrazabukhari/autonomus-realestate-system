'use client';

import { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { MessageSquare, X, Send, Sparkles } from 'lucide-react';
import { cn } from '@/lib/utils';

export default function ChatWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([
    { role: 'assistant', content: 'Greetings. I am Aria, your luxury real estate advisor. How may I assist your property search today?' }
  ]);
  const [input, setInput] = useState('');
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages]);

  const handleSend = () => {
    if (!input.trim()) return;
    
    setMessages([...messages, { role: 'user', content: input }]);
    setInput('');
    
    // Simulate AI response
    setTimeout(() => {
      setMessages(prev => [...prev, { 
        role: 'assistant', 
        content: "I've analyzed your request. I have several off-market estates in that region that match your profile. Would you like me to curate a private digital portfolio for you?" 
      }]);
    }, 1000);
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
            className="fixed bottom-8 right-8 w-[400px] h-[600px] luxury-glass rounded-3xl border border-gold/30 z-[60] shadow-2xl flex flex-col overflow-hidden"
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
              <button onClick={() => setIsOpen(false)} className="text-muted hover:text-gold transition-colors">
                <X className="w-5 h-5" />
              </button>
            </div>

            {/* Messages */}
            <div ref={scrollRef} className="flex-1 overflow-y-auto p-6 space-y-6 scrollbar-thin scrollbar-thumb-gold/20">
              {messages.map((msg, i) => (
                <div key={i} className={cn(
                  "flex flex-col max-w-[80%]",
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
                  className="w-full bg-dark2 border border-gold/20 rounded-xl py-4 pl-6 pr-14 text-cream text-sm focus:border-gold outline-none transition-all"
                />
                <button 
                  onClick={handleSend}
                  className="absolute right-2 top-2 w-10 h-10 bg-gold rounded-lg flex items-center justify-center text-dark hover:bg-white transition-colors"
                >
                  <Send className="w-4 h-4" />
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
