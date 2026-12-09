'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Image from 'next/image';
import { motion } from 'framer-motion';
import { ChevronRight, Search } from 'lucide-react';

export default function HeroSection() {
  const router = useRouter();
  const [searchQuery, setSearchQuery] = useState('');

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      router.push(`/properties?search=${encodeURIComponent(searchQuery)}`);
    } else {
      router.push('/properties');
    }
  };

  const handleCityClick = (city: string) => {
    router.push(`/properties?location=${encodeURIComponent(city)}`);
  };

  return (
    <section className="relative h-screen w-full overflow-hidden flex items-center justify-center">
      {/* Background Image */}
      <div className="absolute inset-0 z-0">
        <Image
          src="/hero-bg.png"
          alt="Luxury Mansion"
          fill
          priority
          className="object-cover scale-110"
        />
        <div className="absolute inset-0 bg-gradient-to-b from-dark/60 via-dark/40 to-dark" />
      </div>

      <div className="relative z-10 max-w-7xl mx-auto px-6 md:px-12 text-center">
        <motion.div
          initial={{ opacity: 0, y: 50 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1, ease: [0.16, 1, 0.3, 1] }}
        >
          <span className="text-gold uppercase tracking-[0.5em] text-[10px] md:text-xs mb-6 block font-bold">
            Redefining the Luxury Real Estate Experience
          </span>
          <h1 className="text-6xl md:text-[120px] font-display text-white mb-10 leading-[0.95] tracking-tight">
            Exquisite <br />
            <span className="italic font-heading text-lgold">Lifestyles</span>
          </h1>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5, duration: 1 }}
          className="max-w-4xl mx-auto"
        >
          <form 
            onSubmit={handleSearch}
            className="luxury-glass p-1.5 rounded-2xl flex flex-col md:flex-row items-center gap-2 group hover:border-gold/30 transition-all duration-700 shadow-2xl"
          >
            <div className="flex-1 flex items-center gap-4 px-8 py-5 w-full">
              <Search className="text-gold w-6 h-6 animate-pulse-slow" />
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="Where would you like to live?"
                className="bg-transparent border-none outline-none text-cream text-lg w-full placeholder:text-muted/50 font-body"
              />
            </div>
            <button 
              type="submit"
              className="luxury-button-primary w-full md:w-auto h-16 px-12 whitespace-nowrap flex items-center justify-center gap-3 group relative overflow-hidden"
            >
              <span className="relative z-10 text-xs uppercase tracking-[0.2em] font-bold">Search Estates</span>
              <ChevronRight className="w-5 h-5 relative z-10 group-hover:translate-x-1 transition-transform" />
            </button>
          </form>
          
          <div className="mt-8 flex flex-wrap justify-center gap-8 md:gap-16 opacity-60">
            {['DHA', 'Clifton', 'Bahria Town', 'Emaar'].map((area) => (
              <span 
                key={area} 
                onClick={() => handleCityClick(area)}
                className="text-[10px] uppercase tracking-[0.3em] text-cream hover:text-gold cursor-pointer transition-colors font-bold"
              >
                {area}
              </span>
            ))}
          </div>
        </motion.div>

        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1, duration: 1 }}
          className="absolute bottom-12 left-1/2 -translate-x-1/2 flex flex-col items-center gap-4"
        >
          <div className="w-[1px] h-20 bg-gradient-to-b from-gold/0 to-gold" />
        </motion.div>
      </div>
    </section>
  );
}
