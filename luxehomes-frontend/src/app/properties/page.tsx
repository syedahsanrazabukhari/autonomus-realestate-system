'use client';

import { useState, useEffect, useMemo, Suspense } from 'react';
import { useSearchParams } from 'next/navigation';
import PropertyCard from '@/components/property/PropertyCard';
import PropertyFilters from '@/components/property/Filters';
import { propertyService, Property } from '@/services/propertyService';
import { motion, AnimatePresence } from 'framer-motion';
import { ChevronLeft, ChevronRight, LayoutGrid, List } from 'lucide-react';

const ITEMS_PER_PAGE = 6;

function PropertiesContent() {
  const searchParams = useSearchParams();
  const [properties, setProperties] = useState<Property[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  
  // State for filters
  const [searchQuery, setSearchQuery] = useState(searchParams?.get('search') || '');
  const [locationFilter, setLocationFilter] = useState(searchParams?.get('location') || 'All');
  const [typeFilter, setTypeFilter] = useState('All');
  const [priceRange, setPriceRange] = useState('All');
  const [bedsFilter, setBedsFilter] = useState('All');
  const [sortBy, setSortBy] = useState('newest');
  
  // State for pagination
  const [currentPage, setCurrentPage] = useState(1);
  const [viewMode, setViewMode] = useState<'grid' | 'list'>('grid');

  useEffect(() => {
    const fetchProperties = async () => {
      try {
        const data = await propertyService.getAll();
        setProperties(data);
      } catch (error) {
        console.error('Failed to fetch properties:', error);
      } finally {
        setIsLoading(false);
      }
    };
    fetchProperties();
  }, []);

  // Filtering Logic
  const filteredProperties = useMemo(() => {
    let result = [...properties];

    if (searchQuery) {
      const q = searchQuery.toLowerCase();
      result = result.filter(p => 
        p.title.toLowerCase().includes(q) || 
        p.city_area.toLowerCase().includes(q) ||
        p.property_type.toLowerCase().includes(q)
      );
    }

    if (locationFilter !== 'All') {
      result = result.filter(p => p.city_area.includes(locationFilter) || p.city === locationFilter);
    }

    if (typeFilter !== 'All') {
      result = result.filter(p => p.property_type.toLowerCase() === typeFilter.toLowerCase());
    }

    if (bedsFilter !== 'All') {
      const minBeds = parseInt(bedsFilter);
      result = result.filter(p => (p.bedrooms || 0) >= minBeds);
    }

    if (priceRange !== 'All') {
      if (priceRange === 'Under 1 Crore') result = result.filter(p => p.price_crore < 1);
      else if (priceRange === '1 Crore - 5 Crore') result = result.filter(p => p.price_crore >= 1 && p.price_crore <= 5);
      else if (priceRange === '5 Crore - 15 Crore') result = result.filter(p => p.price_crore >= 5 && p.price_crore <= 15);
      else if (priceRange === '15 Crore - 40 Crore') result = result.filter(p => p.price_crore >= 15 && p.price_crore <= 40);
      else if (priceRange === '40 Crore+') result = result.filter(p => p.price_crore >= 40);
    }

    // Sort
    if (sortBy === 'price-asc') result.sort((a, b) => a.price_crore - b.price_crore);
    else if (sortBy === 'price-desc') result.sort((a, b) => b.price_crore - a.price_crore);
    
    return result;
  }, [properties, searchQuery, locationFilter, typeFilter, priceRange, bedsFilter, sortBy]);

  // Pagination Logic
  const totalPages = Math.ceil(filteredProperties.length / ITEMS_PER_PAGE);
  const currentItems = filteredProperties.slice(
    (currentPage - 1) * ITEMS_PER_PAGE,
    currentPage * ITEMS_PER_PAGE
  );

  useEffect(() => {
    setCurrentPage(1);
  }, [filteredProperties.length]);

  if (isLoading) return (
    <div className="py-32 text-center">
      <div className="w-12 h-12 border-2 border-gold border-t-transparent rounded-full animate-spin mx-auto mb-4" />
      <p className="text-gold uppercase tracking-widest text-xs">Loading Estates...</p>
    </div>
  );

  return (
    <>
      <header className="mb-12 flex flex-col md:flex-row md:items-end justify-between gap-8">
        <div>
          <span className="text-gold uppercase tracking-[0.3em] text-xs mb-4 block font-bold">Portfolio</span>
          <h1 className="text-5xl md:text-7xl font-heading text-white mb-4 tracking-tight">Elite Residences</h1>
          <p className="text-muted max-w-2xl text-lg">
            Explore our curated selection of {properties.length} ultra-luxury properties across Karachi&apos;s most prestigious locations.
          </p>
        </div>
        
        <div className="flex items-center gap-4 border-b border-gold/10 pb-4">
          <button 
            onClick={() => setViewMode('grid')}
            className={`p-2 transition-colors ${viewMode === 'grid' ? 'text-gold' : 'text-muted hover:text-white'}`}
          >
            <LayoutGrid className="w-5 h-5" />
          </button>
          <button 
            onClick={() => setViewMode('list')}
            className={`p-2 transition-colors ${viewMode === 'list' ? 'text-gold' : 'text-muted hover:text-white'}`}
          >
            <List className="w-5 h-5" />
          </button>
        </div>
      </header>

      <PropertyFilters 
        onSearchChange={setSearchQuery}
        onLocationChange={setLocationFilter}
        onTypeChange={setTypeFilter}
        onPriceChange={setPriceRange}
        onBedsChange={setBedsFilter}
        onSortChange={setSortBy}
        currentValues={{
          search: searchQuery,
          location: locationFilter,
          type: typeFilter,
          price: priceRange,
          beds: bedsFilter,
          sort: sortBy
        }}
      />

      <div className="mb-8 flex items-center justify-between">
        <p className="text-muted text-sm uppercase tracking-widest font-bold">
          Showing <span className="text-gold">{currentItems.length}</span> of <span className="text-gold">{filteredProperties.length}</span> Estates
        </p>
      </div>

      <div className={`grid gap-x-8 gap-y-12 ${viewMode === 'grid' ? 'grid-cols-1 md:grid-cols-2 lg:grid-cols-3' : 'grid-cols-1'}`}>
        <AnimatePresence mode="popLayout">
          {currentItems.map((property, index) => (
            <motion.div
              key={property.id}
              layout
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              exit={{ opacity: 0, scale: 0.9 }}
              transition={{ duration: 0.4 }}
            >
              <PropertyCard property={property} variant={viewMode} priority={index < 3} />
            </motion.div>
          ))}
        </AnimatePresence>
      </div>

      {filteredProperties.length === 0 && (
        <div className="py-32 text-center luxury-glass rounded-3xl border border-dashed border-gold/20">
          <p className="text-gold text-2xl font-heading italic mb-4">No estates match your criteria</p>
          <p className="text-muted max-w-md mx-auto">Our concierge is currently sourcing new off-market properties. Please adjust your filters or contact us for a private search.</p>
          <button 
            onClick={() => {
              setSearchQuery('');
              setLocationFilter('All');
              setTypeFilter('All');
              setPriceRange('All');
              setBedsFilter('All');
            }}
            className="mt-8 text-gold uppercase tracking-widest text-xs font-bold border-b border-gold pb-1 hover:text-white hover:border-white transition-all"
          >
            Clear All Filters
          </button>
        </div>
      )}

      {/* Pagination */}
      {totalPages > 1 && (
        <div className="mt-20 flex justify-center items-center gap-4">
          <button 
            disabled={currentPage === 1}
            onClick={() => setCurrentPage(prev => prev - 1)}
            className="w-12 h-12 rounded-full border border-gold/20 flex items-center justify-center text-gold disabled:opacity-30 hover:bg-gold/10 transition-colors"
          >
            <ChevronLeft className="w-5 h-5" />
          </button>
          
          <div className="flex items-center gap-2">
            {[...Array(totalPages)].map((_, i) => (
              <button
                key={i}
                onClick={() => setCurrentPage(i + 1)}
                className={`w-12 h-12 rounded-full border transition-all duration-500 font-bold text-xs ${
                  currentPage === i + 1 
                  ? 'bg-gold text-dark border-gold shadow-[0_0_15px_rgba(201,169,110,0.4)]' 
                  : 'border-gold/20 text-cream/60 hover:border-gold'
                }`}
              >
                {i + 1}
              </button>
            ))}
          </div>

          <button 
            disabled={currentPage === totalPages}
            onClick={() => setCurrentPage(prev => prev + 1)}
            className="w-12 h-12 rounded-full border border-gold/20 flex items-center justify-center text-gold disabled:opacity-30 hover:bg-gold/10 transition-colors"
          >
            <ChevronRight className="w-5 h-5" />
          </button>
        </div>
      )}
    </>
  );
}

export default function PropertiesPage() {
  return (
    <div className="pt-32 pb-24 px-6 md:px-12 min-h-screen bg-dark">
      <div className="max-w-7xl mx-auto">
        <Suspense fallback={
          <div className="py-32 text-center">
            <div className="w-12 h-12 border-2 border-gold border-t-transparent rounded-full animate-spin mx-auto mb-4" />
            <p className="text-gold uppercase tracking-widest text-xs">Loading Estates...</p>
          </div>
        }>
          <PropertiesContent />
        </Suspense>
      </div>
    </div>
  );
}
