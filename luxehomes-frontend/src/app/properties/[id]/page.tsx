'use client';

import { useEffect, useState } from 'react';
import Image from 'next/image';
import { useParams } from 'next/navigation';
import { 
  Bed, 
  Bath, 
  Square, 
  MapPin, 
  Check, 
  MessageSquare, 
  Phone
} from 'lucide-react';
import Link from 'next/link';
import { propertyService, Property } from '@/services/propertyService';

export default function PropertyDetailPage() {
  const { id } = useParams<{ id: string }>();
  const [property, setProperty] = useState<Property | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchProperty = async () => {
      try {
        const data = await propertyService.getById(id as string);
        setProperty(data);
      } catch (error) {
        console.error('Failed to fetch property:', error);
      } finally {
        setIsLoading(false);
      }
    };
    if (id) fetchProperty();
  }, [id]);

  if (isLoading) return (
    <div className="min-h-screen flex items-center justify-center bg-dark">
      <div className="w-16 h-16 border-4 border-gold border-t-transparent rounded-full animate-spin" />
    </div>
  );

  if (!property) return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-dark text-white">
      <h2 className="text-4xl font-heading mb-4">Estate Not Found</h2>
      <Link href="/properties" className="text-gold hover:underline uppercase tracking-widest text-xs font-bold">Back to Collections</Link>
    </div>
  );

  const amenities = property.amenities || [];

  return (
    <div className="pt-24 min-h-screen bg-dark">
      {/* Hero Gallery */}
      <div className="h-[70vh] w-full relative grid grid-cols-4 gap-2 px-2 pb-2 mt-4">
        <div className="col-span-2 row-span-2 relative overflow-hidden rounded-l-2xl">
          <Image src={property.images[0] || '/hero-bg.png'} alt={property.title} fill className="object-cover" />
        </div>
        <div className="col-span-2 relative overflow-hidden rounded-tr-2xl">
          <Image src={property.images[1] || property.images[0] || '/hero-bg.png'} alt={property.title} fill className="object-cover opacity-70" />
        </div>
        <div className="col-span-2 relative overflow-hidden rounded-br-2xl">
          <Image src={property.images[2] || property.images[0] || '/hero-bg.png'} alt={property.title} fill className="object-cover opacity-70" />
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-6 md:px-12 py-16 grid grid-cols-1 lg:grid-cols-3 gap-16">
        {/* Left Column: Info */}
        <div className="lg:col-span-2">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-6 mb-12">
            <div>
              <div className="flex items-center gap-2 text-gold mb-2">
                <MapPin className="w-4 h-4" />
                <span className="uppercase tracking-widest text-xs font-bold">{property.city_area}, {property.city}</span>
              </div>
              <h1 className="text-5xl font-heading text-white">{property.title}</h1>
            </div>
            <div className="text-right">
              <span className="text-gold text-3xl font-medium">{property.price_display}</span>
              <p className="text-muted text-xs mt-2 uppercase tracking-widest font-bold">Premium Estate</p>
            </div>
          </div>

          <div className="grid grid-cols-3 gap-8 py-8 border-y border-gold/10 mb-12">
            <div className="flex flex-col items-center text-center">
              <Bed className="w-6 h-6 text-gold mb-2" />
              <span className="text-white font-medium text-[10px] uppercase tracking-widest">{property.bedrooms || 0} Bedrooms</span>
            </div>
            <div className="flex flex-col items-center text-center">
              <Bath className="w-6 h-6 text-gold mb-2" />
              <span className="text-white font-medium text-[10px] uppercase tracking-widest">{property.bathrooms || 0} Bathrooms</span>
            </div>
            <div className="flex flex-col items-center text-center">
              <Square className="w-6 h-6 text-gold mb-2" />
              <span className="text-white font-medium text-[10px] uppercase tracking-widest">
                {property.property_type?.toLowerCase() === 'villa' || property.property_type?.toLowerCase() === 'house' || property.property_type?.toLowerCase() === 'plot' 
                  ? `${Math.round(property.area_sqft / 9)} Sq Yds` 
                  : `${property.area_sqft} Sq Ft`}
              </span>
            </div>
          </div>

          <div className="mb-16">
            <h3 className="text-2xl font-heading text-lgold mb-6">About this Estate</h3>
            <p className="text-muted text-lg leading-relaxed mb-8">{property.description}</p>
            
            <div className="relative aspect-video rounded-3xl overflow-hidden border border-gold/10 group cursor-pointer shadow-2xl">
              <Image src="/hero-bg.png" alt="Video Tour" fill className="object-cover opacity-60 group-hover:scale-105 transition-transform duration-700" />
              <div className="absolute inset-0 flex items-center justify-center">
                <div className="w-20 h-20 rounded-full bg-gold/20 backdrop-blur-md border border-gold/40 flex items-center justify-center group-hover:scale-110 transition-transform duration-500">
                  <div className="w-0 h-0 border-t-[10px] border-t-transparent border-l-[15px] border-l-gold border-b-[10px] border-b-transparent ml-1" />
                </div>
              </div>
              <div className="absolute bottom-6 left-6">
                <span className="text-[10px] uppercase tracking-[0.3em] text-white font-bold bg-dark/60 backdrop-blur-md px-4 py-2 rounded-lg">Virtual Video Tour</span>
              </div>
            </div>
          </div>

          <div className="mb-16">
            <h3 className="text-2xl font-heading text-lgold mb-8">Architectural Floor Plan</h3>
            <div className="luxury-glass p-12 rounded-3xl border border-gold/10 flex items-center justify-center bg-dark2/30">
               <div className="text-center">
                 <div className="w-24 h-24 border-2 border-gold/20 rounded-full flex items-center justify-center mx-auto mb-6">
                    <Square className="w-10 h-10 text-gold/40" />
                 </div>
                 <p className="text-muted text-sm uppercase tracking-widest font-bold">Main Level Plan</p>
                 <button className="mt-6 luxury-button-outline py-2 px-6">Download PDF Blueprint</button>
               </div>
            </div>
          </div>

          <div>
            <h3 className="text-2xl font-heading text-lgold mb-8">Exclusive Amenities</h3>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-x-6 gap-y-8">
              {amenities.map((item) => (
                <div key={item} className="flex items-center gap-4 group">
                  <div className="w-8 h-8 rounded-lg bg-gold/5 border border-gold/10 flex items-center justify-center group-hover:bg-gold/20 transition-colors">
                    <Check className="w-4 h-4 text-gold" />
                  </div>
                  <span className="text-cream/80 text-sm font-medium">{item}</span>
                </div>
              ))}
            </div>
          </div>

          <div className="mt-16 pt-16 border-t border-gold/10">
            <h3 className="text-2xl font-heading text-lgold mb-8">Neighborhood Intelligence</h3>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              {[
                { title: 'Education', score: '9.8/10', details: 'Top-rated private & public schools' },
                { title: 'Lifestyle', score: 'A+', details: 'Fine dining & exclusive shopping' },
                { title: 'Transit', score: '8.5/10', details: 'Direct access to major hubs' },
              ].map((item) => (
                <div key={item.title} className="p-6 rounded-2xl bg-dark2/50 border border-gold/5">
                  <h4 className="text-gold text-xs uppercase tracking-widest font-bold mb-2">{item.title}</h4>
                  <p className="text-2xl text-white font-medium mb-1">{item.score}</p>
                  <p className="text-muted text-[10px] uppercase tracking-tighter">{item.details}</p>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Right Column: CTA Card */}
        <div className="lg:col-span-1">
          <div className="sticky top-32 luxury-glass p-8 rounded-3xl border border-gold/20">
            <h4 className="text-2xl font-heading text-white mb-6">Interested in this property?</h4>
            
            <div className="flex flex-col gap-4 mb-8">
              <button className="luxury-button-primary flex items-center justify-center gap-3 w-full">
                <MessageSquare className="w-5 h-5" />
                Ask Aria About This
              </button>
              <button className="luxury-button-outline flex items-center justify-center gap-3 w-full">
                <Phone className="w-5 h-5" />
                Contact Concierge
              </button>
            </div>

            <div className="pt-8 border-t border-gold/10">
              <div className="flex items-center gap-4 mb-4">
                <div className="w-12 h-12 rounded-full bg-gold/20 flex items-center justify-center border border-gold/30">
                  <span className="text-gold font-bold">A</span>
                </div>
                <div>
                  <h5 className="text-white font-medium">Aria Assistant</h5>
                  <p className="text-muted text-xs">Always Available</p>
                </div>
              </div>
              <p className="text-muted text-sm leading-relaxed italic">
                &quot;Hi! I can provide neighborhood statistics, historical price trends, and local school ratings for this specific location. Just ask!&quot;
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
