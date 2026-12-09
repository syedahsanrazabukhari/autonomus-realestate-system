'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { motion } from 'framer-motion';
import { Shield, Key, Mail, ArrowRight, Loader2 } from 'lucide-react';
import axios from 'axios';
import { authService } from '@/services/authService';

export default function AdminLoginPage() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const router = useRouter();

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    setError('');

    try {
      await authService.login({ email, password });
      router.push('/admin');
    } catch (error) {
      setError(
        axios.isAxiosError<{ detail?: string }>(error)
          ? error.response?.data?.detail || 'Invalid executive credentials.'
          : 'Invalid executive credentials.'
      );
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-dark flex items-center justify-center p-6 relative overflow-hidden">
      {/* Background Decorative Elements */}
      <div className="absolute top-[-10%] right-[-10%] w-[500px] h-[500px] bg-gold/5 rounded-full blur-[120px]" />
      <div className="absolute bottom-[-10%] left-[-10%] w-[500px] h-[500px] bg-gold/5 rounded-full blur-[120px]" />

      <motion.div 
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="w-full max-w-md relative"
      >
        <div className="text-center mb-12">
          <div className="w-20 h-20 border-2 border-gold rounded-2xl flex items-center justify-center mx-auto mb-8 rotate-45 group">
            <Shield className="w-10 h-10 text-gold -rotate-45" />
          </div>
          <h1 className="text-4xl font-heading text-white tracking-widest uppercase">Elite Access</h1>
          <p className="text-muted text-xs uppercase tracking-[0.3em] mt-4 font-bold">LuxeHomes Administrative Portal</p>
        </div>

        <div className="luxury-glass p-10 rounded-[2.5rem] border border-gold/20 shadow-2xl">
          <form onSubmit={handleLogin} className="space-y-8">
            <div className="space-y-2">
              <label className="text-gold text-[10px] uppercase tracking-[0.2em] font-bold px-1">Executive Email</label>
              <div className="relative">
                <Mail className="absolute left-4 top-1/2 -translate-y-1/2 w-4 h-4 text-gold/50" />
                <input 
                  required
                  type="email" 
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="w-full bg-dark/50 border border-gold/10 rounded-xl py-4 pl-12 pr-6 text-cream outline-none focus:border-gold transition-all"
                  placeholder="admin@luxehomes.com"
                />
              </div>
            </div>

            <div className="space-y-2">
              <label className="text-gold text-[10px] uppercase tracking-[0.2em] font-bold px-1">Access Key</label>
              <div className="relative">
                <Key className="absolute left-4 top-1/2 -translate-y-1/2 w-4 h-4 text-gold/50" />
                <input 
                  required
                  type="password" 
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  className="w-full bg-dark/50 border border-gold/10 rounded-xl py-4 pl-12 pr-6 text-cream outline-none focus:border-gold transition-all"
                  placeholder="••••••••"
                />
              </div>
            </div>

            {error && (
              <motion.p 
                initial={{ opacity: 0, x: -10 }}
                animate={{ opacity: 1, x: 0 }}
                className="text-red-400 text-[10px] uppercase font-bold tracking-widest text-center"
              >
                {error}
              </motion.p>
            )}

            <button 
              disabled={isLoading}
              className="luxury-button-primary w-full py-5 flex items-center justify-center gap-3 group relative overflow-hidden"
            >
              {isLoading ? (
                <Loader2 className="w-5 h-5 animate-spin" />
              ) : (
                <>
                  <span className="text-xs uppercase tracking-[0.3em] font-bold">Authenticate</span>
                  <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
                </>
              )}
            </button>
          </form>
        </div>

        <p className="text-center mt-12 text-muted text-[10px] uppercase tracking-widest opacity-50">
          Secured by LuxeHomes Global Intelligence Network
        </p>
      </motion.div>
    </div>
  );
}
