'use client';


import { useState } from 'react';
import { Mail, Phone, MapPin, MessageSquare, Send, Globe, Clock } from 'lucide-react';

const CheckCircle2 = ({ className }: { className?: string }) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className={className}><path d="M12 22c5.523 0 10-4.477 10-10S17.523 2 12 2 2 6.477 2 12s4.477 10 10 10z"/><path d="m9 12 2 2 4-4"/></svg>
);

const Linkedin = ({ className }: { className?: string }) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className={className}><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/></svg>
);

import { motion, AnimatePresence } from 'framer-motion';
import Image from 'next/image';

export default function ContactPage() {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isSuccess, setIsSuccess] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    // Simulate API call
    setTimeout(() => {
      setIsSubmitting(false);
      setIsSuccess(true);
    }, 2000);
  };

  return (
    <div className="pt-32 pb-24 px-6 md:px-12 bg-dark min-h-screen">
      <div className="max-w-7xl mx-auto">
        {/* Premium Hero Section */}
        <div className="relative h-[400px] w-full rounded-[3rem] overflow-hidden mb-24 border border-gold/10">
          <Image 
            src="https://images.unsplash.com/photo-1560518883-ce09059eeffa?auto=format&fit=crop&w=1200&q=80" 
            alt="Luxury Office" 
            fill 
            className="object-cover opacity-60" 
          />
          <div className="absolute inset-0 bg-gradient-to-t from-dark via-dark/40 to-transparent" />
          <div className="absolute inset-0 flex flex-col items-center justify-center text-center p-6">
            <motion.span 
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              className="text-gold uppercase tracking-[0.5em] text-xs mb-6 font-bold"
            >
              Contact Our Concierge
            </motion.span>
            <motion.h1 
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2 }}
              className="text-5xl md:text-8xl font-heading text-white tracking-tight"
            >
              Get in <span className="italic text-lgold">Touch</span>
            </motion.h1>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-24 mb-32">
          {/* Contact Info & Details */}
          <div className="space-y-16">
            <div>
              <h2 className="text-4xl font-heading text-white mb-8">Let&apos;s Discuss Your <br />Next Acquisition</h2>
              <p className="text-muted text-lg leading-relaxed max-w-lg">
                Our global advisory team is available for private consultations regarding property acquisition, disposition, and luxury investment strategies.
              </p>
            </div>

            <div className="space-y-8">
              <div className="flex items-start gap-6 group cursor-pointer">
                <div className="w-14 h-14 rounded-full bg-gold/5 flex items-center justify-center text-gold border border-gold/10 group-hover:bg-gold group-hover:text-dark transition-all duration-500">
                  <MapPin className="w-6 h-6" />
                </div>
                <div>
                  <h4 className="text-white font-medium text-lg mb-1">Karachi Headquarters</h4>
                  <p className="text-muted text-sm uppercase tracking-widest leading-relaxed">Street 12, DHA Phase 6, Karachi, Pakistan</p>
                </div>
              </div>

              <div className="flex items-start gap-6 group cursor-pointer">
                <div className="w-14 h-14 rounded-full bg-gold/5 flex items-center justify-center text-gold border border-gold/10 group-hover:bg-gold group-hover:text-dark transition-all duration-500">
                  <Phone className="w-6 h-6" />
                </div>
                <div>
                  <h4 className="text-white font-medium text-lg mb-1">Direct Liaison</h4>
                  <p className="text-muted text-sm uppercase tracking-widest">+92 21 3524 8888</p>
                </div>
              </div>

              <div className="flex items-start gap-6 group cursor-pointer">
                <div className="w-14 h-14 rounded-full bg-gold/5 flex items-center justify-center text-gold border border-gold/10 group-hover:bg-gold group-hover:text-dark transition-all duration-500">
                  <Mail className="w-6 h-6" />
                </div>
                <div>
                  <h4 className="text-white font-medium text-lg mb-1">General Inquiries</h4>
                  <p className="text-muted text-sm uppercase tracking-widest">concierge@luxehomes.pk</p>
                </div>
              </div>
            </div>

            <div className="pt-12 border-t border-gold/10 grid grid-cols-2 md:grid-cols-4 gap-8">
              {[
                { icon: Globe, label: 'Global Offices' },
                { icon: Clock, label: '24/7 Concierge' },
                { icon: MessageSquare, label: 'AI Support' },
                { icon: Linkedin, label: 'Network' },
              ].map((item, i) => (
                <div key={i} className="text-center space-y-3">
                  <item.icon className="w-5 h-5 text-gold/60 mx-auto" />
                  <span className="text-[9px] text-muted uppercase tracking-widest font-bold block">{item.label}</span>
                </div>
              ))}
            </div>
          </div>

          {/* Inquiry Form */}
          <div className="relative">
            <div className="absolute inset-0 bg-gold/5 blur-[100px] rounded-full" />
            <div className="relative luxury-glass p-10 md:p-14 rounded-[3rem] border border-gold/20 shadow-luxury">
              <AnimatePresence mode="wait">
                {!isSuccess ? (
                  <motion.form 
                    key="form"
                    initial={{ opacity: 1 }}
                    exit={{ opacity: 0, y: -20 }}
                    onSubmit={handleSubmit} 
                    className="space-y-8"
                  >
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                      <div className="space-y-2">
                        <label className="text-gold text-[10px] uppercase tracking-[0.2em] font-bold">Full Name</label>
                        <input required type="text" className="w-full bg-dark/50 border border-gold/10 rounded-xl py-4 px-6 text-cream outline-none focus:border-gold transition-all" placeholder="Alexander Vance" />
                      </div>
                      <div className="space-y-2">
                        <label className="text-gold text-[10px] uppercase tracking-[0.2em] font-bold">Phone Number</label>
                        <input required type="tel" className="w-full bg-dark/50 border border-gold/10 rounded-xl py-4 px-6 text-cream outline-none focus:border-gold transition-all" placeholder="+1 (555) 000-0000" />
                      </div>
                    </div>

                    <div className="space-y-2">
                      <label className="text-gold text-[10px] uppercase tracking-[0.2em] font-bold">Email Address</label>
                      <input required type="email" className="w-full bg-dark/50 border border-gold/10 rounded-xl py-4 px-6 text-cream outline-none focus:border-gold transition-all" placeholder="alexander@prestige.com" />
                    </div>

                    <div className="space-y-2">
                      <label className="text-gold text-[10px] uppercase tracking-[0.2em] font-bold">Nature of Inquiry</label>
                      <select className="w-full bg-dark/50 border border-gold/10 rounded-xl py-4 px-6 text-cream outline-none focus:border-gold transition-all appearance-none cursor-pointer">
                        <option>Property Acquisition</option>
                        <option>Asset Disposition</option>
                        <option>Investment Advisory</option>
                        <option>Media Inquiry</option>
                      </select>
                    </div>

                    <div className="space-y-2">
                      <label className="text-gold text-[10px] uppercase tracking-[0.2em] font-bold">Message</label>
                      <textarea required className="w-full bg-dark/50 border border-gold/10 rounded-xl py-4 px-6 text-cream outline-none focus:border-gold transition-all h-32" placeholder="How may we assist you today?"></textarea>
                    </div>

                    <button 
                      disabled={isSubmitting}
                      className="luxury-button-primary w-full py-5 flex items-center justify-center gap-4 group"
                    >
                      {isSubmitting ? (
                        <div className="w-5 h-5 border-2 border-dark border-t-transparent rounded-full animate-spin" />
                      ) : (
                        <>
                          <Send className="w-5 h-5 group-hover:translate-x-1 group-hover:-translate-y-1 transition-transform" />
                          <span className="text-xs uppercase tracking-widest font-bold">Send Inquiry</span>
                        </>
                      )}
                    </button>
                  </motion.form>
                ) : (
                  <motion.div 
                    key="success"
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    className="py-20 text-center space-y-8"
                  >
                    <div className="w-24 h-24 bg-gold/10 rounded-full flex items-center justify-center mx-auto border border-gold/20">
                      <CheckCircle2 className="w-12 h-12 text-gold" />
                    </div>
                    <div>
                      <h3 className="text-3xl font-heading text-white mb-4 tracking-wide">Message Received</h3>
                      <p className="text-muted leading-relaxed">
                        Your inquiry has been prioritized. A dedicated concierge will reach out to you within the next hour.
                      </p>
                    </div>
                    <button 
                      onClick={() => setIsSuccess(false)}
                      className="text-gold uppercase tracking-widest text-xs font-bold border-b border-gold pb-1"
                    >
                      Send another message
                    </button>
                  </motion.div>
                )}
              </AnimatePresence>
            </div>
          </div>
        </div>

        {/* Stay Updated Section */}
        <div className="luxury-glass p-16 md:p-24 rounded-[4rem] border border-gold/10 text-center relative overflow-hidden mb-24">
          <div className="absolute top-0 right-0 w-[400px] h-[400px] bg-gold/5 rounded-full blur-[100px] -translate-y-1/2 translate-x-1/2" />
          <span className="text-gold uppercase tracking-[0.4em] text-xs font-bold mb-6 block">Intelligence</span>
          <h2 className="text-4xl md:text-6xl font-heading text-white mb-10 tracking-tight">Stay Ahead of <br /><span className="italic text-lgold">The Market</span></h2>
          <div className="max-w-xl mx-auto flex flex-col md:flex-row gap-4">
            <input type="email" placeholder="Enter your email for private listings" className="flex-1 bg-dark/50 border border-gold/10 rounded-full px-8 py-4 text-cream outline-none focus:border-gold transition-all" />
            <button className="luxury-button-primary px-12 rounded-full py-4 text-xs uppercase tracking-widest font-bold">Join Elite</button>
          </div>
          <p className="text-muted text-[10px] mt-6 uppercase tracking-widest">Only off-market insights. No spam. Absolute privacy.</p>
        </div>

        {/* Global Hubs Map Placeholder */}
        <div className="relative h-[500px] w-full rounded-[3rem] overflow-hidden border border-gold/10 mb-24 group">
          <Image 
            src="https://images.unsplash.com/photo-1526778548025-fa2f459cd5c1?auto=format&fit=crop&w=1200&q=80" 
            alt="World Map Dark" 
            fill 
            className="object-cover opacity-40 grayscale group-hover:grayscale-0 transition-all duration-1000" 
          />
          <div className="absolute inset-0 bg-dark/40" />
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="luxury-glass p-8 rounded-3xl border border-gold/20 text-center">
              <h4 className="text-white font-heading text-2xl mb-4">Our Local & Global Network</h4>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
                {['KARACHI', 'DUBAI', 'LONDON', 'LAHORE'].map(city => (
                  <div key={city} className="space-y-2">
                    <div className="w-2 h-2 rounded-full bg-gold mx-auto animate-pulse" />
                    <span className="text-[10px] text-cream font-bold tracking-widest">{city}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
