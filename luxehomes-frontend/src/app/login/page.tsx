'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { Lock, Mail, Eye, EyeOff, Loader2, AlertCircle } from 'lucide-react';
import axios from 'axios';
import { authService } from '@/services/authService';

export default function LoginPage() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const router = useRouter();

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    setError(null);

    try {
      await authService.login({ email, password });
      router.push('/admin');
    } catch (error) {
      console.error('Login error:', error);
      setError(
        (axios.isAxiosError<{ detail?: string }>(error) && error.response?.data?.detail) ||
        'Authorization failed. Please check your credentials.'
      );
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-dark flex items-center justify-center p-6">
      <div className="w-full max-w-md">
        <div className="text-center mb-12">
          <Link href="/" className="inline-flex items-center gap-2 mb-8">
            <div className="w-12 h-12 border-2 border-gold rounded-xl flex items-center justify-center">
              <span className="text-gold font-display font-bold text-2xl">L</span>
            </div>
            <span className="font-heading text-3xl tracking-widest text-lgold">LUXEHOMES</span>
          </Link>
          <h1 className="text-3xl font-heading text-white">Admin Access</h1>
          <p className="text-muted mt-2">Enter your credentials to access the command center.</p>
        </div>

        <form onSubmit={handleLogin} className="luxury-glass p-8 rounded-3xl border border-gold/10 space-y-6">
          {error && (
            <div className="bg-red-500/10 border border-red-500/20 rounded-xl p-4 flex items-center gap-3 text-red-500 text-sm">
              <AlertCircle className="w-5 h-5 shrink-0" />
              <p>{error}</p>
            </div>
          )}

          <div>
            <label className="block text-gold text-xs uppercase tracking-[0.2em] font-bold mb-2">Username or Email</label>
            <div className="relative">
              <Mail className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gold/50" />
              <input 
                type="text" 
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="admin"
                required
                className="w-full bg-dark border border-gold/10 rounded-xl py-3 pl-12 pr-4 text-cream outline-none focus:border-gold/50 transition-all"
              />
            </div>
          </div>

          <div>
            <label className="block text-gold text-xs uppercase tracking-[0.2em] font-bold mb-2">Password</label>
            <div className="relative">
              <Lock className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gold/50" />
              <input 
                type={showPassword ? "text" : "password"} 
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••"
                required
                className="w-full bg-dark border border-gold/10 rounded-xl py-3 pl-12 pr-12 text-cream outline-none focus:border-gold/50 transition-all"
              />
              <button 
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                className="absolute right-4 top-1/2 -translate-y-1/2 text-gold/50 hover:text-gold transition-colors"
              >
                {showPassword ? <EyeOff className="w-5 h-5" /> : <Eye className="w-5 h-5" />}
              </button>
            </div>
          </div>

          <button 
            type="submit" 
            disabled={isLoading}
            className="luxury-button-primary w-full py-4 text-lg flex items-center justify-center gap-2"
          >
            {isLoading ? (
              <>
                <Loader2 className="w-5 h-5 animate-spin" />
                Authorizing...
              </>
            ) : (
              'Authorize Access'
            )}
          </button>
        </form>

        <p className="text-center text-muted text-xs mt-8 uppercase tracking-widest">
          Secured by LuxeHomes Quantum Encryption
        </p>
      </div>
    </div>
  );
}
