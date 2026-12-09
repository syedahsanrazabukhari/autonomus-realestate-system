'use client';

import { motion } from 'framer-motion';
import { Award, ShieldCheck, Users, TrendingUp } from 'lucide-react';

const partners = [
  'FORBES', 'ARCHITECTURAL DIGEST', 'MANSION GLOBAL', 'THE WALL STREET JOURNAL', 'ROBB REPORT'
];

export default function TrustSection() {
  return (
    <section className="py-24 bg-dark relative overflow-hidden">
      <div className="max-w-7xl mx-auto px-6 md:px-12">
        {/* Partner Logos */}
        <div className="flex flex-wrap justify-center items-center gap-12 md:gap-24 mb-32 opacity-40 grayscale hover:grayscale-0 transition-all duration-700">
          {partners.map((partner) => (
            <span key={partner} className="text-cream font-heading text-xl md:text-2xl tracking-[0.2em]">{partner}</span>
          ))}
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-20 items-center">
          <motion.div
            initial={{ opacity: 0, x: -50 }}
            whileInView={{ opacity: 1, x: 0 }}
            viewport={{ once: true }}
            className="space-y-8"
          >
            <h2 className="text-4xl md:text-6xl font-heading text-white leading-tight">
              Trusted by the World&apos;s <br />
              <span className="italic text-lgold">Most Discerning Clients</span>
            </h2>
            <p className="text-muted text-lg leading-relaxed">
              For over two decades, LuxeHomes has been the silent partner behind the world&apos;s most significant residential transactions. Our commitment to discretion and excellence is unrivaled.
            </p>
            <div className="grid grid-cols-2 gap-8 pt-8">
              <div className="space-y-2">
                <h4 className="text-3xl text-gold font-medium">$5.2B+</h4>
                <p className="text-muted text-xs uppercase tracking-widest font-bold">Total Sales Volume</p>
              </div>
              <div className="space-y-2">
                <h4 className="text-3xl text-gold font-medium">450+</h4>
                <p className="text-muted text-xs uppercase tracking-widest font-bold">Off-Market Estates</p>
              </div>
            </div>
          </motion.div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {[
              { icon: ShieldCheck, title: 'Absolute Discretion', desc: 'Secure transactions for high-profile individuals.' },
              { icon: Award, title: 'Award Winning', desc: 'Voted #1 Luxury Brokerage for 5 consecutive years.' },
              { icon: Users, title: 'Expert Advisory', desc: 'Direct access to global real estate consultants.' },
              { icon: TrendingUp, title: 'Market Intelligence', desc: 'Proprietary data on emerging luxury hubs.' },
            ].map((item, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.1 }}
                className="luxury-glass p-8 rounded-2xl border border-gold/10 hover:border-gold/30 transition-all group"
              >
                <div className="w-12 h-12 rounded-xl bg-gold/5 flex items-center justify-center text-gold mb-6 group-hover:bg-gold group-hover:text-dark transition-all duration-500">
                  <item.icon className="w-6 h-6" />
                </div>
                <h3 className="text-white font-medium mb-3">{item.title}</h3>
                <p className="text-muted text-sm leading-relaxed">{item.desc}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
