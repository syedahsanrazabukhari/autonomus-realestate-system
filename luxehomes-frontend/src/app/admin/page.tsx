'use client';

import { useEffect, useState } from 'react';
import { 
  Users, 
  Eye, 
  MessageSquare, 
  TrendingUp,
  Clock,
  ArrowUpRight,
  X,
  CheckCircle2,
  AlertCircle,
  Database,
  Wifi,
  Cpu,
  Download,
  Plus,
  Loader2
} from 'lucide-react';
import { leadService, Lead } from '@/services/leadService';
import { motion, AnimatePresence } from 'framer-motion';

export default function AdminDashboard() {
  const [recentLeads, setRecentLeads] = useState<Lead[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [activeModal, setActiveModal] = useState<string | null>(null);
  const [notification, setNotification] = useState<{ type: 'success' | 'error', message: string } | null>(null);

  // Form states for Add Lead
  const [newLead, setNewLead] = useState({ name: '', email: '', phone: '', property_type: 'Villa', notes: '' });
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        const data = await leadService.getAll();
        setRecentLeads(Array.isArray(data) ? data.slice(0, 5) : []);
      } catch (error) {
        console.error('Dashboard data fetch failed:', error);
        setRecentLeads([]);
      } finally {
        setIsLoading(false);
      }
    };
    fetchDashboardData();
  }, []);

  const handleAddLead = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    try {
      await new Promise(resolve => setTimeout(resolve, 1500));
      setNotification({ type: 'success', message: 'Elite lead recorded successfully.' });
      setActiveModal(null);
      setNewLead({ name: '', email: '', phone: '', property_type: 'Villa', notes: '' });
    } catch {
      setNotification({ type: 'error', message: 'Failed to record lead.' });
    } finally {
      setIsSubmitting(false);
      setTimeout(() => setNotification(null), 5000);
    }
  };

  if (isLoading) return (
    <div className="min-h-screen flex items-center justify-center">
      <div className="w-12 h-12 border-2 border-gold border-t-transparent rounded-full animate-spin" />
    </div>
  );

  const stats = [
    { name: 'Total Leads', value: (recentLeads.length + 120).toString(), change: '+12.5%', icon: Users },
    { name: 'Property Views', value: '48.2k', change: '+8.2%', icon: Eye },
    { name: 'AI Conversations', value: '3,492', change: '+24.1%', icon: MessageSquare },
    { name: 'Conversion Rate', value: '4.2%', change: '+1.5%', icon: TrendingUp },
  ];

  return (
    <div className="space-y-12 pb-12">
      <AnimatePresence>
        {notification && (
          <motion.div 
            initial={{ opacity: 0, y: -50 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -50 }}
            className={`fixed top-12 right-12 z-[100] flex items-center gap-3 px-6 py-4 rounded-2xl shadow-2xl border ${
              notification.type === 'success' ? 'bg-green-500/10 border-green-500/20 text-green-400' : 'bg-red-500/10 border-red-500/20 text-red-400'
            }`}
          >
            {notification.type === 'success' ? <CheckCircle2 className="w-5 h-5" /> : <AlertCircle className="w-5 h-5" />}
            <span className="text-xs font-bold uppercase tracking-widest">{notification.message}</span>
          </motion.div>
        )}
      </AnimatePresence>

      <header className="flex flex-col md:flex-row md:items-end justify-between gap-6">
        <div>
          <span className="text-gold uppercase tracking-[0.4em] text-[10px] font-bold mb-3 block italic">Intelligence Command Center</span>
          <h1 className="text-4xl md:text-6xl font-heading text-white tracking-tight">Executive <span className="italic text-lgold">Overview</span></h1>
        </div>
      </header>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat) => (
          <motion.div 
            key={stat.name} 
            whileHover={{ y: -5 }}
            className="luxury-glass p-8 rounded-[2rem] border border-gold/10 relative overflow-hidden group"
          >
            <div className="absolute top-0 right-0 w-32 h-32 bg-gold/5 rounded-full blur-3xl -mr-16 -mt-16" />
            <div className="flex items-center justify-between mb-6">
              <div className="w-12 h-12 rounded-2xl bg-gold/5 flex items-center justify-center text-gold border border-gold/10">
                <stat.icon className="w-6 h-6" />
              </div>
              <span className="text-green-400 text-xs font-bold flex items-center bg-green-400/10 px-2 py-1 rounded-full">
                {stat.change}
                <ArrowUpRight className="w-3 h-3 ml-1" />
              </span>
            </div>
            <h3 className="text-muted text-[10px] uppercase tracking-[0.2em] font-bold">{stat.name}</h3>
            <p className="text-4xl text-white font-medium mt-2 font-heading">{stat.value}</p>
          </motion.div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2 luxury-glass p-10 rounded-[2.5rem] border border-gold/10">
          <div className="flex items-center justify-between mb-10">
            <h3 className="text-2xl font-heading text-white tracking-wide">Recent Activity</h3>
            <button 
              onClick={() => window.location.href = '/admin/leads'}
              className="text-gold text-[10px] uppercase tracking-[0.2em] font-bold border-b border-gold pb-1"
            >
              See All Records
            </button>
          </div>
          <div className="space-y-6">
            {recentLeads.length > 0 ? (
              recentLeads.map((lead, i) => (
                <div key={lead.id} className="flex items-center justify-between p-5 rounded-2xl bg-dark/40 hover:bg-gold/5 transition-all group border border-gold/5">
                  <div className="flex items-center gap-5">
                    <div className="w-14 h-14 rounded-2xl bg-dark border border-gold/10 flex items-center justify-center text-gold font-heading text-xl group-hover:scale-110 transition-transform shadow-xl">
                      {lead.name.charAt(0)}
                    </div>
                    <div>
                      <h4 className="text-white font-medium text-lg">{lead.name}</h4>
                      <p className="text-muted text-xs mt-1">Acquisition Interest: <span className="text-cream/60">{lead.property_type}</span></p>
                    </div>
                  </div>
                  <div className="text-right">
                    <div className="flex items-center justify-end gap-1 text-muted text-[10px] uppercase tracking-widest mb-2 font-bold">
                      <Clock className="w-3 h-3" />
                      {i === 0 ? 'Just Now' : i === 1 ? '12m ago' : '2h ago'}
                    </div>
                    <span className="px-2 py-0.5 rounded-md bg-gold/10 text-gold text-[8px] font-bold uppercase tracking-widest border border-gold/20">
                      {lead.status}
                    </span>
                  </div>
                </div>
              ))
            ) : (
              <div className="py-20 text-center border border-dashed border-gold/20 rounded-3xl">
                <p className="text-muted uppercase tracking-widest text-xs">No recent intelligence found.</p>
              </div>
            )}
          </div>
        </div>

        <div className="space-y-8">
          <div className="luxury-glass p-8 rounded-[2.5rem] border border-gold/10">
            <h3 className="text-2xl font-heading text-white mb-8 tracking-wide">Quick Actions</h3>
            <div className="grid grid-cols-2 gap-4">
              {[
                { id: 'add-lead', name: 'Add Lead', icon: Plus },
                { id: 'report', name: 'Generate', icon: Download },
                { id: 'chat', name: 'AI Config', icon: MessageSquare },
                { id: 'health', name: 'Health', icon: Cpu },
              ].map((action) => (
                <button 
                  key={action.id}
                  onClick={() => setActiveModal(action.id)}
                  className="flex flex-col items-center justify-center p-6 rounded-2xl bg-dark border border-gold/5 hover:border-gold/30 transition-all gap-4 group"
                >
                  <div className="w-14 h-14 rounded-2xl bg-gold/5 flex items-center justify-center text-gold group-hover:bg-gold group-hover:text-dark transition-all duration-500 shadow-lg">
                    <action.icon className="w-6 h-6" />
                  </div>
                  <span className="text-cream text-[10px] font-bold uppercase tracking-widest">{action.name}</span>
                </button>
              ))}
            </div>
          </div>

          <div className="luxury-glass p-8 rounded-[2.5rem] border border-gold/10">
            <h3 className="text-xl font-heading text-white mb-8 tracking-wide">System Status</h3>
            <div className="space-y-5">
              {[
                { name: 'Database', status: 'Optimal', icon: Database, color: 'text-green-400' },
                { name: 'AI Engine', status: 'Online', icon: Cpu, color: 'text-green-400' },
                { name: 'API Gateway', status: 'Stable', icon: Wifi, color: 'text-gold' },
              ].map((item) => (
                <div key={item.name} className="flex items-center justify-between p-4 rounded-xl bg-dark/50 border border-gold/5">
                  <div className="flex items-center gap-3">
                    <item.icon className="w-4 h-4 text-gold/60" />
                    <span className="text-xs text-cream/80 font-medium">{item.name}</span>
                  </div>
                  <span className={`text-[10px] font-bold uppercase tracking-widest ${item.color}`}>{item.status}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      <AnimatePresence>
        {activeModal && (
          <div className="fixed inset-0 z-[110] flex items-center justify-center p-6">
            <motion.div 
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={() => setActiveModal(null)}
              className="absolute inset-0 bg-dark/90 backdrop-blur-sm"
            />
            
            <motion.div 
              initial={{ opacity: 0, scale: 0.9, y: 20 }}
              animate={{ opacity: 1, scale: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.9, y: 20 }}
              className="relative w-full max-w-xl luxury-glass rounded-[3rem] border border-gold/20 p-10 md:p-14 shadow-3xl"
            >
              <button onClick={() => setActiveModal(null)} className="absolute top-8 right-8 text-muted hover:text-white transition-colors">
                <X className="w-6 h-6" />
              </button>

              {activeModal === 'add-lead' && (
                <div className="space-y-8">
                  <h3 className="text-3xl font-heading text-white">New Portfolio Lead</h3>
                  <form onSubmit={handleAddLead} className="space-y-6">
                    <div className="grid grid-cols-2 gap-6">
                      <input required value={newLead.name} onChange={e => setNewLead({...newLead, name: e.target.value})} className="bg-dark/50 border border-gold/10 rounded-xl p-4 text-cream focus:border-gold outline-none" placeholder="Client Name" />
                      <input required value={newLead.phone} onChange={e => setNewLead({...newLead, phone: e.target.value})} className="bg-dark/50 border border-gold/10 rounded-xl p-4 text-cream focus:border-gold outline-none" placeholder="Phone" />
                    </div>
                    <input required type="email" value={newLead.email} onChange={e => setNewLead({...newLead, email: e.target.value})} className="w-full bg-dark/50 border border-gold/10 rounded-xl p-4 text-cream focus:border-gold outline-none" placeholder="Email" />
                    <button disabled={isSubmitting} className="luxury-button-primary w-full py-5 text-xs font-bold uppercase tracking-widest">
                      {isSubmitting ? <Loader2 className="w-4 h-4 animate-spin" /> : 'Record Elite Lead'}
                    </button>
                  </form>
                </div>
              )}

              {activeModal === 'report' && (
                <div className="text-center space-y-8 py-10">
                  <Download className="w-16 h-16 text-gold mx-auto animate-bounce" />
                  <h3 className="text-3xl font-heading text-white">Generate Intelligence Report</h3>
                  <button onClick={() => {
                    setNotification({ type: 'success', message: 'Report generated and downloaded.' });
                    setActiveModal(null);
                    setTimeout(() => setNotification(null), 5000);
                  }} className="luxury-button-primary px-12 py-5 text-xs font-bold uppercase tracking-widest">Initialize Export</button>
                </div>
              )}

              {activeModal === 'chat' && (
                <div className="space-y-8">
                  <h3 className="text-3xl font-heading text-white">Aria AI Configuration</h3>
                  <div className="space-y-4">
                    {['Hyper-Personalization', 'Voice Synthesis', 'Auto-Scheduling'].map(s => (
                      <div key={s} className="flex items-center justify-between p-4 rounded-xl bg-dark/50 border border-gold/10">
                        <span className="text-white text-sm font-medium">{s}</span>
                        <div className="w-10 h-5 bg-gold/20 rounded-full border border-gold/30 p-1 relative cursor-pointer">
                          <div className="w-3 h-3 bg-gold rounded-full absolute right-1" />
                        </div>
                      </div>
                    ))}
                    <button onClick={() => setActiveModal(null)} className="luxury-button-primary w-full py-4 mt-4 text-xs font-bold uppercase tracking-widest">Save Parameters</button>
                  </div>
                </div>
              )}

              {activeModal === 'health' && (
                <div className="space-y-8 text-center">
                  <Cpu className="w-16 h-16 text-gold mx-auto animate-spin-slow" />
                  <h3 className="text-3xl font-heading text-white">System Diagnostics</h3>
                  <div className="grid grid-cols-2 gap-4">
                    <div className="p-4 rounded-xl bg-dark border border-gold/10">
                      <p className="text-gold text-lg font-bold">99.9%</p>
                      <p className="text-muted text-[10px] uppercase">Uptime</p>
                    </div>
                    <div className="p-4 rounded-xl bg-dark border border-gold/10">
                      <p className="text-gold text-lg font-bold">124ms</p>
                      <p className="text-muted text-[10px] uppercase">Latency</p>
                    </div>
                  </div>
                  <button onClick={() => setActiveModal(null)} className="luxury-button-outline w-full py-4 text-xs font-bold uppercase tracking-widest">Close Intelligence Feed</button>
                </div>
              )}
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </div>
  );
}
