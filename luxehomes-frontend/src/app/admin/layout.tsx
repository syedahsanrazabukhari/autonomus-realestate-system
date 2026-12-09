'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { usePathname, useRouter } from 'next/navigation';
import { 
  LayoutDashboard, 
  Users, 
  TrendingUp, 
  Settings, 
  LogOut,
  Home,
  Loader2
} from 'lucide-react';
import { cn } from '@/lib/utils';
import { motion } from 'framer-motion';
import { authService } from '@/services/authService';

const sidebarLinks = [
  { name: 'Overview', href: '/admin', icon: LayoutDashboard },
  { name: 'Leads', href: '/admin/leads', icon: Users },
  { name: 'Analytics', href: '/admin/analytics', icon: TrendingUp },
  { name: 'Settings', href: '/admin/settings', icon: Settings },
];

export default function AdminLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const pathname = usePathname();
  const router = useRouter();
  const [isAuthorized, setIsAuthorized] = useState(false);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Skip auth check for login page if it was nested, but here it's /admin/login
    // which is under this layout if not handled. 
    // Actually /admin/login/page.tsx is under /admin/ (directory)
    // so it WILL use this layout unless we move it or check here.
    if (pathname === '/admin/login') {
      setIsAuthorized(true);
      setIsLoading(false);
      return;
    }

    if (!authService.isAuthenticated()) {
      router.push('/admin/login');
    } else {
      setIsAuthorized(true);
    }
    setIsLoading(false);
  }, [pathname, router]);

  if (isLoading) {
    return (
      <div className="min-h-screen bg-dark flex items-center justify-center">
        <Loader2 className="w-12 h-12 text-gold animate-spin" />
      </div>
    );
  }

  // If we are on the login page, render without the sidebar layout
  if (pathname === '/admin/login') {
    return <>{children}</>;
  }

  if (!isAuthorized) return null;

  return (
    <div className="flex min-h-screen bg-dark text-cream selection:bg-gold/30">
      {/* Sidebar - Higher Z-Index and fixed width */}
      <aside className="w-72 bg-dark2 border-r border-gold/10 flex flex-col fixed inset-y-0 z-50">
        <div className="p-8">
          <Link href="/" className="flex items-center gap-3 group">
            <div className="w-10 h-10 border-2 border-gold rounded-xl flex items-center justify-center group-hover:bg-gold transition-all duration-500">
              <span className="text-gold font-display font-bold text-xl group-hover:text-dark">LH</span>
            </div>
            <div className="flex flex-col">
              <span className="font-heading text-lg tracking-[0.2em] text-white leading-none">LUXE</span>
              <span className="text-gold text-[8px] uppercase tracking-[0.4em] font-bold mt-1">Management</span>
            </div>
          </Link>
        </div>

        <nav className="flex-1 px-4 py-6 space-y-3">
          {sidebarLinks.map((link) => (
            <Link
              key={link.name}
              href={link.href}
              className={cn(
                "flex items-center gap-4 px-5 py-4 rounded-2xl transition-all duration-500 group relative overflow-hidden",
                pathname === link.href 
                  ? "bg-gold text-dark shadow-[0_0_20px_rgba(201,169,110,0.2)]" 
                  : "text-muted hover:bg-gold/5 hover:text-gold"
              )}
            >
              <link.icon className="w-5 h-5 relative z-10" />
              <span className="text-sm font-bold uppercase tracking-widest relative z-10">{link.name}</span>
              {pathname === link.href && (
                <motion.div 
                  layoutId="active-link"
                  className="absolute inset-0 bg-gold"
                />
              )}
            </Link>
          ))}
        </nav>

        <div className="p-6 space-y-2 border-t border-gold/10">
          <Link 
            href="/"
            className="flex items-center gap-4 px-5 py-4 rounded-2xl text-muted hover:bg-gold/5 hover:text-gold transition-all group"
          >
            <Home className="w-5 h-5 group-hover:scale-110 transition-transform" />
            <span className="text-xs font-bold uppercase tracking-widest">Client Portal</span>
          </Link>
          <button 
            onClick={() => authService.logout()}
            className="flex items-center gap-4 px-5 py-4 rounded-2xl text-red-400/70 hover:bg-red-400/5 hover:text-red-400 transition-all w-full text-left group"
          >
            <LogOut className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
            <span className="text-xs font-bold uppercase tracking-widest">Terminate Session</span>
          </button>
        </div>
      </aside>

      {/* Main Content Area - Properly offset from sidebar */}
      <div className="flex-1 ml-72 flex flex-col min-h-screen">
        {/* Main Content - No overlapping navbar */}
        <main className="flex-1 p-8 md:p-12 lg:p-16 relative">
          <div className="max-w-7xl mx-auto">
            {children}
          </div>
        </main>

        {/* Admin Footer */}
        <footer className="px-8 md:px-16 py-8 border-t border-gold/5 text-center">
          <p className="text-muted text-[10px] uppercase tracking-[0.4em]">
            © 2026 LuxeHomes International • Proprietary Administrative Interface
          </p>
        </footer>
      </div>
    </div>
  );
}
