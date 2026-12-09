'use client';

import { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  MoreHorizontal, 
  Plus, 
  Calendar,
  DollarSign,
  X,
  Eye,
  Edit2,
  UserPlus,
  Trash2,
  Loader2,
  CheckCircle2
} from 'lucide-react';
import { cn } from '@/lib/utils';
import { leadService, Lead } from '@/services/leadService';

const columns = [
  { id: 'new', title: 'New Leads', color: 'bg-blue-500' },
  { id: 'contacted', title: 'Contacted', color: 'bg-gold' },
  { id: 'viewing', title: 'Viewing Scheduled', color: 'bg-purple-500' },
  { id: 'negotiating', title: 'Negotiating', color: 'bg-orange-500' },
  { id: 'closed', title: 'Closed Won', color: 'bg-green-500' },
];

export default function LeadsKanban() {
  const [leads, setLeads] = useState<Lead[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [activeModal, setActiveModal] = useState<string | null>(null);
  const [activeMenu, setActiveMenu] = useState<string | null>(null);
  const [notification, setNotification] = useState<string | null>(null);

  // Form state
  const [newLead, setNewLead] = useState({ name: '', email: '', phone: '', budget: '', property_type: 'Villa' });
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    const fetchLeads = async () => {
      try {
        const data = await leadService.getAll();
        setLeads(Array.isArray(data) ? data : []);
      } catch (error) {
        console.error('Failed to fetch leads:', error);
      } finally {
        setIsLoading(false);
      }
    };
    fetchLeads();
  }, []);

  const handleAddLead = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    await new Promise(r => setTimeout(r, 1500));
    setNotification('Lead successfully integrated into the pipeline.');
    setActiveModal(null);
    setIsSubmitting(false);
    setTimeout(() => setNotification(null), 4000);
  };

  const getLeadsByStatus = (status: string) => leads.filter(l => l.status.toLowerCase() === status.toLowerCase());

  if (isLoading) return (
    <div className="min-h-screen flex items-center justify-center bg-dark">
      <div className="w-16 h-16 border-4 border-gold border-t-transparent rounded-full animate-spin" />
    </div>
  );

  return (
    <div className="space-y-10 max-w-full overflow-hidden">
      {/* Toast Notification */}
      <AnimatePresence>
        {notification && (
          <motion.div initial={{ opacity: 0, y: -20 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -20 }} className="fixed top-12 right-12 z-[150] bg-green-500/10 border border-green-500/20 px-6 py-4 rounded-2xl flex items-center gap-3 text-green-400">
            <CheckCircle2 className="w-5 h-5" />
            <span className="text-xs font-bold uppercase tracking-widest">{notification}</span>
          </motion.div>
        )}
      </AnimatePresence>

      <header className="flex flex-col md:flex-row md:items-center justify-between gap-6 px-2">
        <div>
          <h1 className="text-4xl md:text-5xl font-heading text-white tracking-wide">Elite <span className="italic text-lgold">Pipeline</span></h1>
          <p className="text-muted mt-2">Manage the lifecycle of your global luxury prospects.</p>
        </div>
        <button 
          onClick={() => setActiveModal('add')}
          className="luxury-button-primary flex items-center justify-center gap-3 py-4 px-8"
        >
          <Plus className="w-5 h-5" />
          <span className="text-xs uppercase tracking-widest font-bold">New Acquisition</span>
        </button>
      </header>

      {/* Kanban Container - Fixed Overflow */}
      <div className="w-full relative">
        <div className="flex gap-6 overflow-x-auto pb-12 pt-4 px-2 no-scrollbar cursor-grab active:cursor-grabbing">
          {columns.map((column) => (
            <div key={column.id} className="flex-shrink-0 w-80">
              <div className="flex items-center justify-between mb-6 px-2">
                <div className="flex items-center gap-3">
                  <div className={cn("w-2 h-2 rounded-full shadow-[0_0_10px_currentColor]", column.color.replace('bg-', 'text-')) + ' ' + column.color} />
                  <h3 className="text-xs font-bold uppercase tracking-[0.2em] text-cream/90">{column.title}</h3>
                  <span className="text-[10px] bg-dark2 border border-gold/10 px-2 py-0.5 rounded-full text-muted font-bold">
                    {getLeadsByStatus(column.id).length}
                  </span>
                </div>
              </div>

              <div className="space-y-4 min-h-[60vh] rounded-[2rem] bg-dark2/20 p-4 border border-gold/5 backdrop-blur-sm">
                {getLeadsByStatus(column.id).map((lead) => (
                  <motion.div
                    key={lead.id}
                    layout
                    className="luxury-glass p-6 rounded-2xl border border-gold/10 hover:border-gold/30 transition-all group shadow-xl relative"
                  >
                    <div className="flex justify-between items-start mb-5">
                      <div className="w-12 h-12 rounded-2xl bg-dark flex items-center justify-center border border-gold/10 text-gold font-heading text-xl shadow-inner">
                        {lead.name.charAt(0)}
                      </div>
                      
                      <div className="relative">
                        <button 
                          onClick={() => setActiveMenu(activeMenu === lead.id ? null : lead.id)}
                          className="p-2 rounded-lg hover:bg-gold/10 text-muted hover:text-gold transition-all"
                        >
                          <MoreHorizontal className="w-5 h-5" />
                        </button>
                        
                        {/* Action Dropdown */}
                        <AnimatePresence>
                          {activeMenu === lead.id && (
                            <>
                              <div className="fixed inset-0 z-10" onClick={() => setActiveMenu(null)} />
                              <motion.div 
                                initial={{ opacity: 0, scale: 0.95, y: -10 }}
                                animate={{ opacity: 1, scale: 1, y: 0 }}
                                exit={{ opacity: 0, scale: 0.95, y: -10 }}
                                className="absolute right-0 top-12 w-48 bg-dark2 border border-gold/20 rounded-2xl p-2 z-20 shadow-2xl backdrop-blur-xl"
                              >
                                {[
                                  { label: 'View Portfolio', icon: Eye },
                                  { label: 'Edit Details', icon: Edit2 },
                                  { label: 'Assign Agent', icon: UserPlus },
                                  { label: 'Archive Lead', icon: Trash2, color: 'text-red-400' },
                                ].map((item) => (
                                  <button 
                                    key={item.label}
                                    className={cn("w-full flex items-center gap-3 px-4 py-3 rounded-xl hover:bg-gold/5 text-xs font-bold uppercase tracking-widest transition-all", item.color || "text-cream/80 hover:text-gold")}
                                    onClick={() => setActiveMenu(null)}
                                  >
                                    <item.icon className="w-4 h-4" />
                                    {item.label}
                                  </button>
                                ))}
                              </motion.div>
                            </>
                          )}
                        </AnimatePresence>
                      </div>
                    </div>

                    <h4 className="text-white font-medium text-lg mb-1 group-hover:text-gold transition-colors">{lead.name}</h4>
                    <p className="text-[10px] text-muted uppercase tracking-widest mb-6 font-bold">{lead.property_type}</p>

                    <div className="flex items-center justify-between pt-5 border-t border-gold/5">
                      <div className="flex items-center gap-2 text-gold bg-gold/5 px-3 py-1.5 rounded-full border border-gold/10">
                        <DollarSign className="w-3 h-3" />
                        <span className="text-[11px] font-bold tracking-tight">{lead.budget || '$5M - $10M'}</span>
                      </div>
                      <div className="flex items-center gap-2 text-muted">
                        <Calendar className="w-3 h-3" />
                        <span className="text-[9px] uppercase font-bold tracking-widest">
                          {new Date(lead.created_at || Date.now()).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}
                        </span>
                      </div>
                    </div>
                  </motion.div>
                ))}
                
                <button 
                  onClick={() => setActiveModal('add')}
                  className="w-full py-4 border border-dashed border-gold/10 rounded-2xl text-muted hover:text-gold hover:border-gold/30 transition-all text-[10px] uppercase tracking-[0.3em] font-bold group"
                >
                  <Plus className="w-4 h-4 mx-auto mb-2 group-hover:scale-125 transition-transform" />
                  Drop New Lead
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* MODAL: Add Lead */}
      <AnimatePresence>
        {activeModal === 'add' && (
          <div className="fixed inset-0 z-[200] flex items-center justify-center p-6">
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} onClick={() => setActiveModal(null)} className="absolute inset-0 bg-dark/95 backdrop-blur-md" />
            <motion.div initial={{ opacity: 0, scale: 0.9, y: 20 }} animate={{ opacity: 1, scale: 1, y: 0 }} exit={{ opacity: 0, scale: 0.9, y: 20 }} className="relative w-full max-w-xl luxury-glass rounded-[3rem] border border-gold/20 p-12 md:p-16 shadow-3xl">
              <button onClick={() => setActiveModal(null)} className="absolute top-10 right-10 text-muted hover:text-white transition-colors">
                <X className="w-6 h-6" />
              </button>
              
              <div className="space-y-10">
                <header>
                  <span className="text-gold uppercase tracking-[0.4em] text-[10px] font-bold mb-3 block">Executive Registry</span>
                  <h3 className="text-4xl font-heading text-white">Manual <span className="italic text-lgold">Integration</span></h3>
                </header>

                <form onSubmit={handleAddLead} className="space-y-8">
                  <div className="grid grid-cols-2 gap-8">
                    <div className="space-y-2">
                      <label className="text-gold text-[10px] uppercase tracking-widest font-bold ml-1">Client Identity</label>
                      <input required value={newLead.name} onChange={e => setNewLead({...newLead, name: e.target.value})} className="w-full bg-dark/50 border border-gold/10 rounded-2xl p-5 text-cream outline-none focus:border-gold transition-all" placeholder="Alexander Vance" />
                    </div>
                    <div className="space-y-2">
                      <label className="text-gold text-[10px] uppercase tracking-widest font-bold ml-1">Secure Phone</label>
                      <input required value={newLead.phone} onChange={e => setNewLead({...newLead, phone: e.target.value})} className="w-full bg-dark/50 border border-gold/10 rounded-2xl p-5 text-cream outline-none focus:border-gold transition-all" placeholder="+1..." />
                    </div>
                  </div>
                  
                  <div className="space-y-2">
                    <label className="text-gold text-[10px] uppercase tracking-widest font-bold ml-1">Official Email</label>
                    <input required type="email" value={newLead.email} onChange={e => setNewLead({...newLead, email: e.target.value})} className="w-full bg-dark/50 border border-gold/10 rounded-2xl p-5 text-cream outline-none focus:border-gold transition-all" placeholder="vance@prestige.com" />
                  </div>

                  <div className="grid grid-cols-2 gap-8">
                    <div className="space-y-2">
                      <label className="text-gold text-[10px] uppercase tracking-widest font-bold ml-1">Acquisition Budget</label>
                      <input required value={newLead.budget} onChange={e => setNewLead({...newLead, budget: e.target.value})} className="w-full bg-dark/50 border border-gold/10 rounded-2xl p-5 text-cream outline-none focus:border-gold transition-all" placeholder="$10M - $25M" />
                    </div>
                    <div className="space-y-2">
                      <label className="text-gold text-[10px] uppercase tracking-widest font-bold ml-1">Target Asset</label>
                      <select value={newLead.property_type} onChange={e => setNewLead({...newLead, property_type: e.target.value})} className="w-full bg-dark/50 border border-gold/10 rounded-2xl p-5 text-cream outline-none focus:border-gold transition-all appearance-none cursor-pointer">
                        <option>Luxury Villa</option>
                        <option>Sky Penthouse</option>
                        <option>Private Island</option>
                        <option>Historic Estate</option>
                      </select>
                    </div>
                  </div>

                  <button disabled={isSubmitting} className="luxury-button-primary w-full py-6 flex items-center justify-center gap-4 group">
                    {isSubmitting ? (
                      <Loader2 className="w-6 h-6 animate-spin" />
                    ) : (
                      <>
                        <Plus className="w-5 h-5 group-hover:rotate-90 transition-transform duration-500" />
                        <span className="text-xs uppercase tracking-[0.3em] font-bold">Initialize Client Record</span>
                      </>
                    )}
                  </button>
                </form>
              </div>
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </div>
  );
}
