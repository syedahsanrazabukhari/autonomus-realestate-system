'use client';

import Image from 'next/image';
import Link from 'next/link';
import { motion } from 'framer-motion';
import { Bed, Bath, Square, MapPin } from 'lucide-react';
import { cn } from '@/lib/utils';

import { Property } from '@/services/propertyService';

interface PropertyCardProps {
  property: Property;
  variant?: 'grid' | 'list';
  priority?: boolean;
}

export default function PropertyCard({ property, variant = 'grid', priority = false }: PropertyCardProps) {
  // Use price_display from backend for PKR formatting
  const displayPrice = property.price_display;
  
  // Calculate Sq Yds for houses (common in Karachi)
  const pType = property.property_type?.toLowerCase() || '';
  const sqYds = pType === 'villa' || pType === 'house' || pType === 'plot' 
    ? Math.round(property.area_sqft / 9) 
    : null;

  return (
    <motion.div
      whileHover={{ y: variant === 'grid' ? -10 : 0, x: variant === 'list' ? 10 : 0 }}
      className={cn(
        "luxury-card group overflow-hidden",
        variant === 'list' ? "flex flex-col md:flex-row h-auto md:h-[300px]" : ""
      )}
    >
      <Link href={`/properties/${property.id}`} className={variant === 'list' ? "flex flex-col md:flex-row w-full" : ""}>
        <div className={cn(
          "relative overflow-hidden",
          variant === 'grid' ? "h-[300px] w-full" : "h-[250px] md:h-full w-full md:w-[400px]"
        )}>
          <Image
            src={property.images[0] || '/hero-bg.png'}
            alt={property.title}
            fill
            sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"
            priority={priority}
            className="object-cover transition-transform duration-1000 group-hover:scale-110"
          />
          <div className="absolute top-4 left-4 bg-gold/90 text-dark px-4 py-1 rounded-full text-[10px] font-bold uppercase tracking-widest z-10">
            {property.property_type}
          </div>
          <div className="absolute inset-0 bg-gradient-to-t from-dark/60 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-700" />
        </div>

        <div className={cn(
          "p-8 flex flex-col justify-between flex-1",
          variant === 'list' ? "md:p-10" : ""
        )}>
          <div>
            <div className="flex items-start justify-between mb-4">
              <div>
                <h3 className={cn(
                  "font-heading text-lgold group-hover:text-gold transition-colors duration-500",
                  variant === 'grid' ? "text-2xl" : "text-3xl"
                )}>{property.title}</h3>
                <div className="flex items-center gap-2 text-muted text-xs uppercase tracking-widest mt-2">
                  <MapPin className="w-3 h-3 text-gold" />
                  <span>{property.city_area}, {property.city}</span>
                </div>
              </div>
              <div className={cn(
                "text-gold font-bold tracking-tighter",
                variant === 'grid' ? "text-xl" : "text-2xl"
              )}>{displayPrice}</div>
            </div>
            
            {variant === 'list' && (
              <p className="text-muted text-sm line-clamp-2 mb-8 max-w-xl">
                Experience unparalleled luxury in this exquisite {property.property_type.toLowerCase()} located in the heart of {property.city_area}. Features world-class amenities and bespoke design.
              </p>
            )}
          </div>

          <div className="grid grid-cols-3 gap-6 pt-6 border-t border-gold/10 text-muted text-[10px] uppercase tracking-widest font-bold">
            <div className="flex items-center gap-2">
              <Bed className="w-4 h-4 text-gold/60" />
              <span>{property.bedrooms || 0} <span className="hidden sm:inline">Beds</span></span>
            </div>
            <div className="flex items-center gap-2">
              <Bath className="w-4 h-4 text-gold/60" />
              <span>{property.bathrooms || 0} <span className="hidden sm:inline">Baths</span></span>
            </div>
            <div className="flex items-center gap-2">
              <Square className="w-4 h-4 text-gold/60" />
              <span>
                {sqYds ? `${sqYds} Sq Yds` : `${property.area_sqft} Sq Ft`}
              </span>
            </div>
          </div>
        </div>
      </Link>
    </motion.div>
  );
}
