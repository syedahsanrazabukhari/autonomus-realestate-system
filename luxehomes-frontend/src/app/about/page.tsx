'use client';


import Image from 'next/image';
import { motion } from 'framer-motion';
import { Globe, Heart } from 'lucide-react';

const Rocket = ({ className }: { className?: string }) => (
  <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className={className}><path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4.5c1.62-1.63 5-2.5 5-2.5"/><path d="M12 15v5s3.03-.55 4.5-2c1.63-1.62 2.5-5 2.5-5"/></svg>
);

export default function AboutPage() {
  return (
    <div className="pt-32 pb-24 px-6 md:px-12 bg-dark">
      <div className="max-w-7xl mx-auto">
        {/* Hero Section */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center mb-40">
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 1 }}
          >
            <span className="text-gold uppercase tracking-[0.3em] text-xs mb-6 block font-bold">Since 2004</span>
            <h1 className="text-5xl md:text-7xl font-heading text-white mb-8 leading-tight">
              Defining the <br />
              <span className="italic text-lgold">Art of Living</span>
            </h1>
            <p className="text-muted text-lg leading-relaxed mb-8">
              Founded on the principles of discretion, excellence, and innovation, LuxeHomes has spent over two decades redefining what it means to acquire and live in the world&apos;s most prestigious properties. We don&apos;t just sell houses; we curate lifestyles for the world&apos;s most discerning individuals.
            </p>
            <div className="grid grid-cols-2 gap-8">
              <div className="space-y-1">
                <h4 className="text-4xl text-gold font-medium font-heading tracking-tighter">20+</h4>
                <p className="text-muted text-[10px] uppercase tracking-widest font-bold">Years of Mastery</p>
              </div>
              <div className="space-y-1">
                <h4 className="text-4xl text-gold font-medium font-heading tracking-tighter">$15B+</h4>
                <p className="text-muted text-[10px] uppercase tracking-widest font-bold">Portfolio Value</p>
              </div>
            </div>
          </motion.div>
          <motion.div 
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 1 }}
            className="relative h-[650px] rounded-3xl overflow-hidden shadow-luxury border border-gold/10"
          >
            <Image 
              src="https://images.unsplash.com/photo-1577412647305-991150c7d163?auto=format&fit=crop&w=1200&q=80" 
              alt="Luxury Office Interior" 
              fill 
              className="object-cover" 
            />
            <div className="absolute inset-0 bg-gradient-to-t from-dark/80 via-transparent to-transparent" />
          </motion.div>
        </div>

        {/* Mission & Vision Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-40">
          <motion.div 
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="luxury-glass p-12 md:p-16 rounded-[3rem] border border-gold/10 flex flex-col justify-between"
          >
            <div>
              <div className="w-16 h-16 rounded-full bg-gold/5 flex items-center justify-center text-gold mb-10 border border-gold/20">
                <Heart className="w-8 h-8" />
              </div>
              <h2 className="text-3xl font-heading text-white mb-6">Our Mission</h2>
              <p className="text-muted text-lg leading-relaxed">
                To provide an uncompromising level of service that transcends the traditional real estate transaction, fostering lifelong relationships built on absolute trust and unparalleled results.
              </p>
            </div>
          </motion.div>

          <motion.div 
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: 0.2 }}
            className="luxury-glass p-12 md:p-16 rounded-[3rem] border border-gold/10 flex flex-col justify-between"
          >
            <div>
              <div className="w-16 h-16 rounded-full bg-gold/5 flex items-center justify-center text-gold mb-10 border border-gold/20">
                <Rocket className="w-8 h-8" />
              </div>
              <h2 className="text-3xl font-heading text-white mb-6">Our Vision</h2>
              <p className="text-muted text-lg leading-relaxed">
                To remain the global benchmark for luxury real estate by continuously evolving at the intersection of human intuition and artificial intelligence, ensuring our clients stay ahead of the market.
              </p>
            </div>
          </motion.div>
        </div>

        {/* Leadership Section */}
        <div className="mb-40">
          <div className="text-center mb-20">
            <span className="text-gold uppercase tracking-[0.4em] text-xs font-bold mb-4 block">Leadership</span>
            <h2 className="text-4xl md:text-6xl font-heading text-white">The Minds Behind <br /><span className="italic text-lgold">The Excellence</span></h2>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8">
            {[
              { name: 'Alexander Vance', role: 'Chief Executive Officer', image: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=600&q=80' },
              { name: 'Elena Rodriguez', role: 'Global Sales Director', image: 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=600&q=80' },
              { name: 'Marcus Thorne', role: 'Head of AI Development', image: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=600&q=80' },
              { name: 'Sophia Chen', role: 'Marketing Strategy', image: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=600&q=80' },
            ].map((leader, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.1 }}
                className="group cursor-pointer"
              >
                <div className="relative aspect-[4/5] rounded-2xl overflow-hidden mb-6 border border-gold/10">
                  <Image src={leader.image} alt={leader.name} fill className="object-cover transition-transform duration-700 group-hover:scale-110" />
                  <div className="absolute inset-0 bg-gradient-to-t from-dark/80 via-transparent to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500" />
                </div>
                <h4 className="text-white font-heading text-xl mb-1 group-hover:text-gold transition-colors">{leader.name}</h4>
                <p className="text-gold text-[10px] uppercase tracking-[0.2em] font-bold">{leader.role}</p>
              </motion.div>
            ))}
          </div>
        </div>

        {/* Karachi Reach */}
        <div className="luxury-glass p-16 md:p-24 rounded-[4rem] border border-gold/10 text-center relative overflow-hidden mb-24">
          <div className="absolute -top-1/2 -left-1/4 w-[600px] h-[600px] bg-gold/5 rounded-full blur-[120px]" />
          <Globe className="w-12 h-12 text-gold mx-auto mb-10 animate-spin-slow" />
          <h2 className="text-4xl md:text-6xl font-heading text-white mb-8 tracking-tight">
            Pakistan&apos;s Premier <br /><span className="italic text-lgold">Luxury Hub</span>
          </h2>
          <p className="text-muted text-lg max-w-2xl mx-auto mb-12">
            Our roots are deep in Karachi, but our reach is global. With a focus on Pakistan&apos;s most exclusive markets and strategic partnerships in Dubai and London, we bridge the gap between local excellence and international standards.
          </p>
          <div className="flex flex-wrap justify-center gap-10 opacity-30">
            {['KARACHI', 'DUBAI', 'LONDON', 'LAHORE', 'ISLAMABAD'].map(city => (
              <span key={city} className="text-cream font-bold tracking-[0.4em] text-xs">{city}</span>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
