'use client';

import { motion } from 'framer-motion';

export default function Logo({ className = "" }: { className?: string }) {
  return (
    <div className={`flex items-center gap-3 group cursor-pointer ${className}`}>
      <div className="relative">
        <div className="w-12 h-12 border border-gold/30 rounded-full flex items-center justify-center group-hover:border-gold transition-all duration-700 overflow-hidden bg-dark">
          {/* Stylized 'LH' inside a shield/diamond shape */}
          <svg viewBox="0 0 100 100" className="w-8 h-8 fill-none stroke-gold stroke-[1.5] group-hover:scale-110 transition-transform duration-700">
            {/* Elegant Roof Shape */}
            <path d="M50 20 L80 45 V80 H20 V45 Z" strokeOpacity="0.3" />
            {/* Stylized L */}
            <path d="M40 35 V65 H55" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
            {/* Stylized H */}
            <path d="M60 35 V65 M45 50 H60" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
            
            {/* Decorative Diamond */}
            <path d="M50 5 L95 50 L50 95 L5 50 Z" strokeOpacity="0.1" />
          </svg>
          
          {/* Shimmer Effect */}
          <motion.div 
            className="absolute inset-0 bg-gradient-to-tr from-transparent via-white/10 to-transparent -translate-x-full group-hover:translate-x-full transition-transform duration-1000"
          />
        </div>
        {/* Outer Glow */}
        <div className="absolute -inset-1 bg-gold/10 blur-md rounded-full opacity-0 group-hover:opacity-100 transition-opacity duration-700" />
      </div>
      
      <div className="flex flex-col">
        <span className="font-heading text-xl tracking-[0.3em] text-lgold group-hover:text-gold transition-colors duration-500 leading-none">LUXEHOMES</span>
        <span className="text-[7px] uppercase tracking-[0.6em] text-gold/60 group-hover:text-gold/90 transition-colors duration-500 mt-1">Estates & Mansions</span>
      </div>
    </div>
  );
}
