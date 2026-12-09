'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { motion, AnimatePresence } from 'framer-motion';
import { Menu, X, MessageSquare } from 'lucide-react';
import { cn } from '@/lib/utils';

import Logo from './Logo';

const navLinks = [
  { name: 'Home', href: '/' },
  { name: 'Properties', href: '/properties' },
  { name: 'About', href: '/about' },
  { name: 'Contact', href: '/contact' },
];

export default function Navbar() {
  const [isScrolled, setIsScrolled] = useState(false);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const pathname = usePathname();

  useEffect(() => {
    const handleScroll = () => {
      setIsScrolled(window.scrollY > 20);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const scrollToAria = () => {
    const ariaSection = document.getElementById('aria-section');
    if (ariaSection) {
      ariaSection.scrollIntoView({ behavior: 'smooth' });
    }
  };

  return (
    <nav
      className={cn(
        'fixed top-0 left-0 right-0 z-50 transition-all duration-700 py-6 px-6 md:px-12',
        isScrolled ? 'bg-dark/80 backdrop-blur-xl border-b border-gold/10 py-4 shadow-luxury' : 'bg-transparent'
      )}
    >
      <div className="max-w-[1400px] mx-auto flex items-center justify-between">
        <Link href="/">
          <Logo />
        </Link>

        {/* Desktop Navigation */}
        <div className="hidden lg:flex items-center gap-12">
          {navLinks.map((link) => (
            <Link
              key={link.name}
              href={link.href}
              className={cn(
                'text-[11px] font-bold uppercase tracking-[0.25em] transition-all duration-500 hover:text-gold relative group',
                pathname === link.href ? 'text-gold' : 'text-cream/70'
              )}
            >
              {link.name}
              <span className={cn(
                "absolute -bottom-2 left-0 h-[1px] bg-gold transition-all duration-500",
                pathname === link.href ? "w-full" : "w-0 group-hover:w-full"
              )} />
            </Link>
          ))}
          <button 
            onClick={scrollToAria}
            className="luxury-button-primary py-2.5 px-8 flex items-center gap-3 group relative overflow-hidden"
          >
            <div className="absolute inset-0 bg-white/10 translate-x-[-100%] group-hover:translate-x-[100%] transition-transform duration-700 ease-in-out" />
            <MessageSquare className="w-4 h-4" />
            <span className="text-xs uppercase tracking-widest font-bold">Talk to Aria</span>
          </button>
        </div>

        {/* Mobile Toggle */}
        <button
          className="md:hidden text-gold p-2"
          onClick={() => setIsMobileMenuOpen(!isMobileMenuOpen)}
        >
          {isMobileMenuOpen ? <X /> : <Menu />}
        </button>
      </div>

      {/* Mobile Menu */}
      <AnimatePresence>
        {isMobileMenuOpen && (
          <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -20 }}
            className="fixed inset-0 top-[72px] bg-dark z-40 md:hidden p-8 flex flex-col gap-8"
          >
            {navLinks.map((link) => (
              <Link
                key={link.name}
                href={link.href}
                onClick={() => setIsMobileMenuOpen(false)}
                className={cn(
                  'text-2xl font-heading tracking-widest',
                  pathname === link.href ? 'text-gold' : 'text-cream'
                )}
              >
                {link.name}
              </Link>
            ))}
            <button className="luxury-button-primary mt-4 flex items-center justify-center gap-2">
              <MessageSquare className="w-5 h-5" />
              <span>Talk to Aria</span>
            </button>
          </motion.div>
        )}
      </AnimatePresence>
    </nav>
  );
}
