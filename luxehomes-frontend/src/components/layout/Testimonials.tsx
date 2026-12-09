'use client';

import { motion } from 'framer-motion';
import { Quote } from 'lucide-react';

const testimonials = [
  {
    name: 'Alexander Rossi',
    role: 'CEO, Horizon Ventures',
    text: 'LuxeHomes redefined my expectation of real estate. Their AI assistant, Aria, found me a property before it even hit the public market.',
  },
  {
    name: 'Isabella Chen',
    role: 'Architectural Designer',
    text: 'The curation here is unmatched. Every property is a masterpiece of design and engineering. A truly premium experience.',
  },
  {
    name: 'Julian Sterling',
    role: 'Private Collector',
    text: 'Discretion and excellence are clearly their pillars. The seamless integration of technology and personal service is the future.',
  },
];

export default function Testimonials() {
  return (
    <section className="py-24 px-6 md:px-12 max-w-7xl mx-auto">
      <div className="text-center mb-16">
        <span className="text-gold uppercase tracking-widest text-xs mb-4 block">What Our Clients Say</span>
        <h2 className="text-4xl md:text-5xl font-heading text-white">Voices of Excellence</h2>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        {testimonials.map((t, index) => (
          <motion.div
            key={t.name}
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: index * 0.2 }}
            className="p-8 rounded-2xl bg-dark2/50 border border-gold/5 relative"
          >
            <Quote className="w-10 h-10 text-gold/20 absolute top-6 right-6" />
            <p className="text-cream/80 italic mb-8 leading-relaxed">&quot;{t.text}&quot;</p>
            <div>
              <h4 className="text-gold font-medium">{t.name}</h4>
              <p className="text-muted text-xs uppercase tracking-widest mt-1">{t.role}</p>
            </div>
          </motion.div>
        ))}
      </div>
    </section>
  );
}
