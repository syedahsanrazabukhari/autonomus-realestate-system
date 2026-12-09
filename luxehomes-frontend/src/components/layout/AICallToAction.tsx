'use client';

import { motion } from 'framer-motion';
import { MessageSquare, Sparkles, Mic } from 'lucide-react';

export default function AICallToAction() {
  const openChat = () => window.dispatchEvent(new CustomEvent('open-chat'));
  const openVoice = () => window.dispatchEvent(new CustomEvent('open-voice-assistant'));

  return (
    <section id="aria-section" className="py-24 px-6 md:px-12 bg-dark2 relative overflow-hidden">
      {/* Decorative Elements */}
      <div className="absolute top-0 right-0 w-[500px] h-[500px] bg-gold/5 rounded-full blur-[120px] -translate-y-1/2 translate-x-1/2" />
      <div className="absolute bottom-0 left-0 w-[300px] h-[300px] bg-gold/5 rounded-full blur-[100px] translate-y-1/2 -translate-x-1/2" />

      <div className="max-w-7xl mx-auto luxury-glass rounded-3xl p-12 md:p-20 relative z-10 overflow-hidden">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
          <div>
            <div className="inline-flex items-center gap-2 px-4 py-1 rounded-full bg-gold/10 border border-gold/20 mb-8">
              <Sparkles className="w-4 h-4 text-gold" />
              <span className="text-gold text-xs uppercase tracking-widest font-medium">Next-Gen Real Estate</span>
            </div>
            <h2 className="text-4xl md:text-6xl font-heading text-white mb-8 leading-tight">
              Meet Aria, Your Personal <br />
              <span className="italic text-lgold">AI Concierge</span>
            </h2>
            <p className="text-muted text-lg mb-12 leading-relaxed">
              Experience a new way of finding your dream home. Aria uses advanced AI to understand your preferences, schedule viewings, and provide instant insights into the market.
            </p>
            <div className="flex flex-col sm:flex-row gap-4">
              <button 
                onClick={openChat}
                className="luxury-button-primary flex items-center justify-center gap-3"
              >
                <MessageSquare className="w-5 h-5" />
                Start Chatting
              </button>
              <button 
                onClick={openVoice}
                className="luxury-button-outline flex items-center justify-center gap-3"
              >
                <Mic className="w-5 h-5" />
                Voice Assistant
              </button>
            </div>
          </div>

          <div className="relative">
            <div className="aspect-square rounded-full border border-gold/10 flex items-center justify-center p-8 animate-pulse">
              <div className="aspect-square w-full rounded-full border border-gold/20 flex items-center justify-center p-8">
                <div className="aspect-square w-full rounded-full bg-gradient-to-br from-gold/20 to-transparent flex items-center justify-center">
                  <motion.div
                    animate={{ 
                      scale: [1, 1.1, 1],
                      opacity: [0.5, 0.8, 0.5]
                    }}
                    transition={{ 
                      duration: 4,
                      repeat: Infinity,
                      ease: "easeInOut"
                    }}
                    className="w-32 h-32 bg-gold rounded-full blur-2xl opacity-20"
                  />
                  <div className="absolute inset-0 flex items-center justify-center">
                    <div className="w-24 h-24 rounded-full border-2 border-gold flex items-center justify-center shadow-[0_0_50px_rgba(201,169,110,0.3)]">
                      <span className="text-gold font-display text-4xl font-bold tracking-tighter">A</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            {/* Floating Info Cards */}
            <motion.div
              animate={{ y: [0, -10, 0] }}
              transition={{ duration: 3, repeat: Infinity, ease: "easeInOut" }}
              className="absolute -top-4 -right-4 luxury-glass px-6 py-4 rounded-xl border border-gold/20 shadow-xl"
            >
              <p className="text-gold text-xs font-bold mb-1 uppercase tracking-tighter">Market Insight</p>
              <p className="text-cream text-sm">Prices in Malibu are up 12%</p>
            </motion.div>

            <motion.div
              animate={{ y: [0, 10, 0] }}
              transition={{ duration: 4, repeat: Infinity, ease: "easeInOut", delay: 1 }}
              className="absolute -bottom-4 -left-4 luxury-glass px-6 py-4 rounded-xl border border-gold/20 shadow-xl"
            >
              <p className="text-gold text-xs font-bold mb-1 uppercase tracking-tighter">Recommendation</p>
              <p className="text-cream text-sm">New villa matching your style</p>
            </motion.div>
          </div>
        </div>
      </div>
    </section>
  );
}
