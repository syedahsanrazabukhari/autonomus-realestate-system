'use client';

import { motion } from 'framer-motion';
import Image from 'next/image';
import { ArrowUpRight } from 'lucide-react';
import Link from 'next/link';

const locations = [
  { name: 'DHA Phase 8', properties: '124 Estates', image: 'https://images.unsplash.com/photo-1613490493576-7fde63acd811' },
  { name: 'Clifton', properties: '86 Apartments', image: 'https://images.unsplash.com/photo-1545324418-cc1a3fa10c00' },
  { name: 'Bahria Town', properties: '210 Villas', image: 'https://images.unsplash.com/photo-1600585154340-be6161a56a0c' },
  { name: 'Emaar Oceanfront', properties: '45 Penthouses', image: 'https://images.unsplash.com/photo-1512917774080-9991f1c4c750' },
];

export default function LocationsSection() {
  return (
    <section className="py-24 bg-dark2">
      <div className="max-w-7xl mx-auto px-6 md:px-12">
        <div className="flex flex-col md:flex-row items-end justify-between mb-16 gap-6">
          <div className="max-w-2xl">
            <span className="text-gold uppercase tracking-widest text-xs mb-4 block font-bold">Local Presence</span>
            <h2 className="text-4xl md:text-5xl font-heading text-white tracking-tight">Karachi&apos;s Finest</h2>
            <p className="text-muted mt-4 leading-relaxed">Explore Pakistan&apos;s most prestigious postcodes. From coastal retreats in Emaar to architectural masterpieces in DHA, we define luxury in Karachi.</p>
          </div>
          <Link href="/properties" className="text-gold text-xs uppercase tracking-widest font-bold flex items-center gap-2 group">
            Explore All Locations
            <ArrowUpRight className="w-4 h-4 group-hover:translate-x-1 group-hover:-translate-y-1 transition-transform" />
          </Link>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {locations.map((loc, i) => (
            <motion.div
              key={i}
              initial={{ opacity: 0, scale: 0.95 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
              className="relative aspect-[3/4] rounded-2xl overflow-hidden group cursor-pointer"
            >
              <Image 
                src={loc.image} 
                alt={loc.name} 
                fill 
                className="object-cover transition-transform duration-1000 group-hover:scale-110" 
              />
              <div className="absolute inset-0 bg-gradient-to-t from-dark/90 via-dark/20 to-transparent" />
              <div className="absolute bottom-8 left-8 right-8">
                <h3 className="text-2xl font-heading text-white mb-1">{loc.name}</h3>
                <p className="text-gold text-xs uppercase tracking-widest font-bold">{loc.properties}</p>
                
                <div className="mt-6 pt-6 border-t border-white/10 opacity-0 group-hover:opacity-100 transition-opacity duration-500">
                  <span className="text-white text-[10px] uppercase tracking-widest font-bold flex items-center gap-2">
                    View Listings <ArrowUpRight className="w-3 h-3" />
                  </span>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
