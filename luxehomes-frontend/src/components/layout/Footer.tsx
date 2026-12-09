import Link from 'next/link';
import { Mail, Phone, MapPin } from 'lucide-react';

const SocialIcons = {
  Facebook: () => (
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>
  ),
  Instagram: () => (
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>
  ),
  Twitter: () => (
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M22 4s-.7 2.1-2 3.4c1.6 10-9.4 17.3-18 11.6 2.2.1 4.4-.6 6-2C3 15.5.5 9.6 3 5c2.2 2.6 5.6 4.1 9 4-.9-4.2 4-6.6 7-3.8 1.1 0 3-1.2 3-1.2z"/></svg>
  ),
};

const footerLinks = {
  company: [
    { name: 'About Us', href: '/about' },
    { name: 'Properties', href: '/properties' },
    { name: 'Contact', href: '/contact' },
    { name: 'Privacy Policy', href: '#' },
  ],
  services: [
    { name: 'Buy a Home', href: '/properties' },
    { name: 'Sell a Home', href: '#' },
    { name: 'Luxury Rentals', href: '#' },
    { name: 'AI Assistance', href: '#' },
  ],
};

export default function Footer() {
  return (
    <footer className="bg-dark2 border-t border-gold/10 pt-20 pb-10 px-6 md:px-12">
      <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-12 mb-16">
        {/* Company Info */}
        <div className="flex flex-col gap-6">
          <Link href="/" className="flex items-center gap-2">
            <div className="w-10 h-10 border-2 border-gold rounded-lg flex items-center justify-center">
              <span className="text-gold font-display font-bold text-xl">L</span>
            </div>
            <span className="font-heading text-2xl tracking-widest text-lgold">LUXEHOMES</span>
          </Link>
          <p className="text-muted leading-relaxed">
            Redefining the luxury real estate experience through cutting-edge technology and unparalleled personal service.
          </p>
          <div className="flex gap-4">
            {[SocialIcons.Facebook, SocialIcons.Instagram, SocialIcons.Twitter].map((Icon, i) => (
              <Link key={i} href="#" className="w-10 h-10 rounded-full border border-gold/20 flex items-center justify-center text-gold hover:bg-gold hover:text-dark transition-all duration-300">
                <Icon />
              </Link>
            ))}
          </div>
        </div>

        {/* Quick Links */}
        <div>
          <h4 className="font-heading text-xl text-gold mb-6 uppercase tracking-widest">Company</h4>
          <ul className="flex flex-col gap-4">
            {footerLinks.company.map((link) => (
              <li key={link.name}>
                <Link href={link.href} className="text-cream/70 hover:text-gold transition-colors duration-300 text-sm uppercase tracking-wider">
                  {link.name}
                </Link>
              </li>
            ))}
          </ul>
        </div>

        {/* Services */}
        <div>
          <h4 className="font-heading text-xl text-gold mb-6 uppercase tracking-widest">Services</h4>
          <ul className="flex flex-col gap-4">
            {footerLinks.services.map((link) => (
              <li key={link.name}>
                <Link href={link.href} className="text-cream/70 hover:text-gold transition-colors duration-300 text-sm uppercase tracking-wider">
                  {link.name}
                </Link>
              </li>
            ))}
          </ul>
        </div>

        {/* Contact Info */}
        <div>
          <h4 className="font-heading text-xl text-gold mb-6 uppercase tracking-widest">Contact</h4>
          <ul className="flex flex-col gap-6">
            <li className="flex gap-4 text-cream/70">
              <MapPin className="w-5 h-5 text-gold shrink-0" />
              <span className="text-sm">Street 12, DHA Phase 6, Karachi, Pakistan</span>
            </li>
            <li className="flex gap-4 text-cream/70">
              <Phone className="w-5 h-5 text-gold shrink-0" />
              <span className="text-sm">+92 21 3524 8888</span>
            </li>
            <li className="flex gap-4 text-cream/70">
              <Mail className="w-5 h-5 text-gold shrink-0" />
              <span className="text-sm">concierge@luxehomes.pk</span>
            </li>
          </ul>
        </div>
      </div>

      <div className="max-w-7xl mx-auto pt-8 border-t border-gold/5 flex flex-col md:flex-row items-center justify-between gap-4">
        <p className="text-muted text-xs uppercase tracking-widest">
          © {new Date().getFullYear()} LUXEHOMES. ALL RIGHTS RESERVED.
        </p>
        <p className="text-muted text-xs uppercase tracking-widest">
          DESIGNED FOR EXCELLENCE
        </p>
      </div>
    </footer>
  );
}
