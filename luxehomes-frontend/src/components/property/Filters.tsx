'use client';

import { useState } from 'react';
import { Search, ChevronDown, SlidersHorizontal, X } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

interface PropertyFiltersProps {
  onSearchChange: (val: string) => void;
  onLocationChange: (val: string) => void;
  onTypeChange: (val: string) => void;
  onPriceChange: (val: string) => void;
  onBedsChange: (val: string) => void;
  onSortChange: (val: string) => void;
  currentValues: {
    search: string;
    location: string;
    type: string;
    price: string;
    beds: string;
    sort: string;
  };
}

export default function PropertyFilters({
  onSearchChange,
  onLocationChange,
  onTypeChange,
  onPriceChange,
  onBedsChange,
  onSortChange,
  currentValues
}: PropertyFiltersProps) {
  const [isOpen, setIsOpen] = useState(false);
  const [isSortOpen, setIsSortOpen] = useState(false);

  const sortOptions = [
    { label: 'Newest First', value: 'newest' },
    { label: 'Price: Low to High', value: 'price-asc' },
    { label: 'Price: High to Low', value: 'price-desc' },
  ];

  const locations = ['All', 'DHA Phase 8', 'DHA Phase 6', 'DHA Phase 5', 'Clifton', 'Bahria Town', 'Emaar Crescent Bay', 'PECHS', 'Gulshan-e-Iqbal', 'North Nazimabad', 'Malir Cantt', 'KDA Scheme 1', 'Garden East', 'Gulshan-e-Maymar'];
  const types = ['All', 'Villa', 'Apartment', 'Penthouse', 'Mansion', 'Plot', 'Studio', 'Duplex', 'House'];

  return (
    <div className="w-full mb-12">
      <div className="flex flex-col lg:flex-row gap-4 items-center">
        <div className="flex-1 w-full luxury-glass rounded-xl flex items-center px-6 py-4 gap-4 border border-gold/10 focus-within:border-gold/40 transition-all">
          <Search className="w-5 h-5 text-gold" />
          <input 
            type="text" 
            value={currentValues.search}
            onChange={(e) => onSearchChange(e.target.value)}
            placeholder="Search by title, location, or estate type..."
            className="bg-transparent border-none outline-none text-cream w-full placeholder:text-muted/50 font-medium"
          />
          {currentValues.search && (
            <button onClick={() => onSearchChange('')} className="text-muted hover:text-white">
              <X className="w-4 h-4" />
            </button>
          )}
        </div>
        
        <div className="flex items-center gap-4 w-full lg:w-auto">
          <button 
            onClick={() => setIsOpen(!isOpen)}
            className={`luxury-button-outline py-4 px-8 flex items-center gap-3 w-full lg:w-auto justify-center transition-all ${isOpen ? 'bg-gold/10 border-gold' : ''}`}
          >
            <SlidersHorizontal className="w-4 h-4" />
            <span className="text-xs uppercase tracking-widest font-bold">Filters</span>
          </button>
          
          <div className="relative hidden md:block">
            <button 
              onClick={() => setIsSortOpen(!isSortOpen)}
              className="luxury-glass rounded-xl px-6 py-4 flex items-center gap-4 cursor-pointer group border border-gold/10 hover:border-gold/30 transition-all"
            >
              <span className="text-cream/80 text-xs uppercase tracking-widest font-bold whitespace-nowrap">
                Sort: <span className="text-gold">{sortOptions.find(o => o.value === currentValues.sort)?.label}</span>
              </span>
              <ChevronDown className={`w-4 h-4 text-gold transition-transform duration-500 ${isSortOpen ? 'rotate-180' : ''}`} />
            </button>

            <AnimatePresence>
              {isSortOpen && (
                <motion.div
                  initial={{ opacity: 0, y: 10, scale: 0.95 }}
                  animate={{ opacity: 1, y: 0, scale: 1 }}
                  exit={{ opacity: 0, y: 10, scale: 0.95 }}
                  className="absolute top-full right-0 mt-2 w-64 luxury-glass rounded-xl border border-gold/20 p-2 z-30 shadow-2xl overflow-hidden"
                >
                  {sortOptions.map((opt) => (
                    <button
                      key={opt.value}
                      onClick={() => {
                        onSortChange(opt.value);
                        setIsSortOpen(false);
                      }}
                      className={`w-full text-left px-4 py-3 rounded-lg text-xs uppercase tracking-widest font-bold transition-all ${
                        currentValues.sort === opt.value ? 'bg-gold text-dark' : 'text-cream hover:bg-gold/10'
                      }`}
                    >
                      {opt.label}
                    </button>
                  ))}
                </motion.div>
              )}
            </AnimatePresence>
          </div>
        </div>
      </div>

      <AnimatePresence>
        {isOpen && (
          <motion.div 
            initial={{ height: 0, opacity: 0 }}
            animate={{ height: 'auto', opacity: 1 }}
            exit={{ height: 0, opacity: 0 }}
            className="overflow-hidden"
          >
            <div className="mt-6 luxury-glass rounded-2xl p-8 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10 border border-gold/20 shadow-luxury">
              <div>
                <label className="block text-gold text-[10px] uppercase tracking-[0.3em] font-bold mb-4">Prime Location</label>
                <select 
                  value={currentValues.location}
                  onChange={(e) => onLocationChange(e.target.value)}
                  className="bg-dark/50 border border-gold/10 rounded-xl w-full p-4 text-cream outline-none focus:border-gold transition-all appearance-none cursor-pointer"
                >
                  {locations.map(loc => <option key={loc} value={loc}>{loc}</option>)}
                </select>
              </div>
              <div>
                <label className="block text-gold text-[10px] uppercase tracking-[0.3em] font-bold mb-4">Estate Type</label>
                <select 
                  value={currentValues.type}
                  onChange={(e) => onTypeChange(e.target.value)}
                  className="bg-dark/50 border border-gold/10 rounded-xl w-full p-4 text-cream outline-none focus:border-gold transition-all appearance-none cursor-pointer"
                >
                  {types.map(t => <option key={t} value={t}>{t}</option>)}
                </select>
              </div>
              <div>
                <label className="block text-gold text-[10px] uppercase tracking-[0.3em] font-bold mb-4">Investment Range</label>
                <select 
                  value={currentValues.price}
                  onChange={(e) => onPriceChange(e.target.value)}
                  className="bg-dark/50 border border-gold/10 rounded-xl w-full p-4 text-cream outline-none focus:border-gold transition-all appearance-none cursor-pointer"
                >
                  <option>All</option>
                  <option>Under 1 Crore</option>
                  <option>1 Crore - 5 Crore</option>
                  <option>5 Crore - 15 Crore</option>
                  <option>15 Crore - 40 Crore</option>
                  <option>40 Crore+</option>
                </select>
              </div>
              <div>
                <label className="block text-gold text-[10px] uppercase tracking-[0.3em] font-bold mb-4">Bedrooms</label>
                <div className="flex gap-2">
                  {['All', '3', '5', '8'].map((n) => (
                    <button 
                      key={n} 
                      onClick={() => onBedsChange(n)}
                      className={`flex-1 py-4 border rounded-xl transition-all text-xs font-bold ${
                        currentValues.beds === n ? 'bg-gold border-gold text-dark' : 'border-gold/10 text-cream hover:border-gold/40'
                      }`}
                    >
                      {n === 'All' ? 'ANY' : n + '+'}
                    </button>
                  ))}
                </div>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
