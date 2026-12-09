'use client';

import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import PropertyCard from './PropertyCard';
import { propertyService, Property } from '@/services/propertyService';
import Link from 'next/link';

export default function FeaturedProperties() {
  const [properties, setProperties] = useState<Property[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchProperties = async () => {
      try {
        const data = await propertyService.getAll({ limit: 6, is_featured: true });
        setProperties(data);
      } catch (error) {
        console.error('Failed to fetch properties:', error);
      } finally {
        setIsLoading(false);
      }
    };
    fetchProperties();
  }, []);

  if (isLoading) return (
    <div className="py-24 text-center">
      <div className="w-12 h-12 border-2 border-gold border-t-transparent rounded-full animate-spin mx-auto mb-4" />
      <p className="text-gold uppercase tracking-widest text-xs">Curating Masterpieces...</p>
    </div>
  );

  return (
    <section className="py-24 px-6 md:px-12 max-w-7xl mx-auto">
      <div className="flex flex-col md:flex-row items-end justify-between mb-16 gap-6">
        <div className="max-w-2xl">
          <span className="text-gold uppercase tracking-widest text-xs mb-4 block font-bold">Curated Selection</span>
          <h2 className="text-4xl md:text-5xl font-heading text-white tracking-tight">Featured Estates</h2>
          <p className="text-muted mt-4 leading-relaxed">Discover our most prestigious properties, each selected for its unique architectural significance and prime location.</p>
        </div>
        <Link 
          href="/properties"
          className="luxury-button-outline whitespace-nowrap hover:bg-gold hover:text-dark transition-all duration-500 py-3 px-8 rounded-full border border-gold text-xs uppercase tracking-widest font-bold"
        >
          View All Properties
        </Link>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
        {properties.map((property, index) => (
          <motion.div
            key={property.id}
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: index * 0.2 }}
          >
            <PropertyCard property={property} priority={index < 3} />
          </motion.div>
        ))}
      </div>
    </section>
  );
}
