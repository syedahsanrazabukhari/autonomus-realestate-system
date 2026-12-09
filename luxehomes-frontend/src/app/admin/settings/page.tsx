'use client';

import { useState, type Dispatch, type SetStateAction } from 'react';
import { 
  Bell, 
  MessageSquare, 
  Database, 
  Globe, 
  User,
  Key,
  CheckCircle2,
  Loader2,
  Save,
  RotateCcw,
  Smartphone,
} from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { cn } from '@/lib/utils';

export default function SettingsPage() {
  const [isSaving, setIsSaving] = useState(false);
  const [notification, setNotification] = useState<string | null>(null);

  // Form states
  const [profile, setProfile] = useState({ name: 'Alexander Vance', email: 'vance@luxehomes.com', bio: 'Global Sales Director & Luxury Estate Specialist' });
  const [aiConfig, setAiConfig] = useState({ autoReply: true, voiceSync: true, scheduling: false });
  const [notifications, setNotifications] = useState({ email: true, push: true, weekly: false });

  const handleSave = async () => {
    setIsSaving(true);
    await new Promise(r => setTimeout(r, 1500));
    setIsSaving(false);
    setNotification('System configuration updated successfully.');
    setTimeout(() => setNotification(null), 4000);
  };

  const handleDiscard = () => {
    setProfile({ name: 'Alexander Vance', email: 'vance@luxehomes.com', bio: 'Global Sales Director & Luxury Estate Specialist' });
    setAiConfig({ autoReply: true, voiceSync: true, scheduling: false });
    setNotifications({ email: true, push: true, weekly: false });
    setNotification('Changes reverted to baseline.');
    setTimeout(() => setNotification(null), 3000);
  };

  const toggleSwitch = <K extends string, T extends Record<K, boolean>>(
    key: K,
    setState: Dispatch<SetStateAction<T>>
  ) => setState((state) => ({ ...state, [key]: !state[key] }));

  return (
    <div className="max-w-5xl space-y-12 pb-20">
      <AnimatePresence>
        {notification && (
          <motion.div initial={{ opacity: 0, y: -20 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -20 }} className="fixed top-12 right-12 z-[100] bg-gold/10 border border-gold/20 px-6 py-4 rounded-2xl flex items-center gap-3 text-gold">
            <CheckCircle2 className="w-5 h-5" />
            <span className="text-xs font-bold uppercase tracking-widest">{notification}</span>
          </motion.div>
        )}
      </AnimatePresence>

      <header>
        <span className="text-gold uppercase tracking-[0.4em] text-[10px] font-bold mb-3 block italic">Environment Configuration</span>
        <h1 className="text-4xl md:text-6xl font-heading text-white tracking-tight">System <span className="italic text-lgold">Settings</span></h1>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-12">
        {/* Navigation / Shortcuts */}
        <div className="lg:col-span-1 space-y-4">
          <div className="luxury-glass p-8 rounded-[2rem] border border-gold/10">
            <h3 className="text-white text-sm font-bold uppercase tracking-widest mb-8">Executive Profile</h3>
            <div className="flex flex-col items-center text-center space-y-4">
              <div className="w-24 h-24 rounded-full border-2 border-gold p-1">
                <img src="https://i.pravatar.cc/200?img=11" alt="Admin" className="w-full h-full rounded-full object-cover grayscale hover:grayscale-0 transition-all duration-700" />
              </div>
              <div>
                <h4 className="text-white font-medium text-lg">{profile.name}</h4>
                <p className="text-gold text-[10px] uppercase font-bold tracking-widest mt-1">Super Administrator</p>
              </div>
            </div>
          </div>

          <div className="luxury-glass p-6 rounded-[2rem] border border-gold/10 space-y-2">
            {['Account', 'AI Parameters', 'Data Hub', 'Security'].map(item => (
              <button key={item} className="w-full text-left px-4 py-3 rounded-xl hover:bg-gold/5 text-muted hover:text-gold text-[10px] font-bold uppercase tracking-widest transition-all">
                {item}
              </button>
            ))}
          </div>
        </div>

        {/* Main Settings Form */}
        <div className="lg:col-span-2 space-y-12">
          {/* Account & Profile */}
          <section className="space-y-6">
            <div className="flex items-center gap-4 px-2">
              <User className="w-5 h-5 text-gold" />
              <h3 className="text-gold text-xs uppercase tracking-[0.3em] font-bold">Account & Security</h3>
            </div>
            
            <div className="luxury-glass p-8 rounded-[2.5rem] border border-gold/10 space-y-8">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                <div className="space-y-2">
                  <label className="text-[10px] uppercase tracking-widest text-muted font-bold">Public Alias</label>
                  <input value={profile.name} onChange={e => setProfile({...profile, name: e.target.value})} className="w-full bg-dark/50 border border-gold/10 rounded-xl p-4 text-cream outline-none focus:border-gold transition-all" />
                </div>
                <div className="space-y-2">
                  <label className="text-[10px] uppercase tracking-widest text-muted font-bold">Executive Email</label>
                  <input value={profile.email} onChange={e => setProfile({...profile, email: e.target.value})} className="w-full bg-dark/50 border border-gold/10 rounded-xl p-4 text-cream outline-none focus:border-gold transition-all" />
                </div>
              </div>
              
              <div className="space-y-2">
                <label className="text-[10px] uppercase tracking-widest text-muted font-bold">Professional Bio</label>
                <textarea value={profile.bio} onChange={e => setProfile({...profile, bio: e.target.value})} className="w-full bg-dark/50 border border-gold/10 rounded-xl p-4 text-cream outline-none focus:border-gold transition-all h-24 resize-none" />
              </div>

              <div className="pt-4 border-t border-gold/5">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-4">
                    <div className="w-10 h-10 rounded-lg bg-gold/5 flex items-center justify-center text-gold">
                      <Key className="w-5 h-5" />
                    </div>
                    <div>
                      <h4 className="text-white text-xs font-bold uppercase tracking-widest">Master Password</h4>
                      <p className="text-muted text-[10px] mt-1 italic">Last rotated 12 days ago</p>
                    </div>
                  </div>
                  <button className="text-gold text-[10px] font-bold uppercase tracking-widest hover:text-white transition-colors">Update Key</button>
                </div>
              </div>
            </div>
          </section>

          {/* AI Configuration */}
          <section className="space-y-6">
            <div className="flex items-center gap-4 px-2">
              <MessageSquare className="w-5 h-5 text-gold" />
              <h3 className="text-gold text-xs uppercase tracking-[0.3em] font-bold">Aria AI Intelligence</h3>
            </div>
            
            <div className="luxury-glass p-8 rounded-[2.5rem] border border-gold/10 space-y-6">
              {[
                { id: 'autoReply' as const, label: 'Autonomous Response', desc: 'Allow Aria to initiate contact with new leads.', icon: Smartphone },
                { id: 'voiceSync' as const, label: 'Voice Synthesis Engine', desc: 'Enable realistic vocal interactions in concierge mode.', icon: Globe },
                { id: 'scheduling' as const, label: 'Smart Scheduling', desc: 'AI manages agent calendars for property viewings.', icon: Database },
              ].map((s) => (
                <div key={s.id} className="flex items-center justify-between p-6 rounded-2xl bg-dark/40 border border-gold/5 hover:border-gold/20 transition-all">
                  <div className="flex items-center gap-5">
                    <div className="w-10 h-10 rounded-xl bg-gold/5 flex items-center justify-center text-gold">
                      <s.icon className="w-5 h-5" />
                    </div>
                    <div>
                      <h4 className="text-white text-sm font-bold uppercase tracking-widest">{s.label}</h4>
                      <p className="text-muted text-[10px] mt-1 italic">{s.desc}</p>
                    </div>
                  </div>
                  <button 
                    onClick={() => toggleSwitch(s.id, setAiConfig)}
                    className={cn(
                      "w-12 h-6 rounded-full p-1 transition-all duration-500",
                      aiConfig[s.id as keyof typeof aiConfig] ? "bg-gold" : "bg-dark2 border border-gold/20"
                    )}
                  >
                    <motion.div 
                      animate={{ x: aiConfig[s.id as keyof typeof aiConfig] ? 24 : 0 }}
                      className={cn("w-4 h-4 rounded-full", aiConfig[s.id as keyof typeof aiConfig] ? "bg-dark" : "bg-gold/40")}
                    />
                  </button>
                </div>
              ))}
            </div>
          </section>

          {/* Notifications */}
          <section className="space-y-6">
            <div className="flex items-center gap-4 px-2">
              <Bell className="w-5 h-5 text-gold" />
              <h3 className="text-gold text-xs uppercase tracking-[0.3em] font-bold">Notification Protocols</h3>
            </div>
            
            <div className="luxury-glass p-8 rounded-[2.5rem] border border-gold/10 space-y-6">
              <div className="flex items-center justify-between">
                <div>
                  <h4 className="text-white text-sm font-bold uppercase tracking-widest">Lead Alert Sensitivity</h4>
                  <p className="text-muted text-[10px] mt-1">Receive immediate alerts for new high-value prospects.</p>
                </div>
                <button 
                  onClick={() => toggleSwitch('push', setNotifications)}
                  className={cn(
                    "w-12 h-6 rounded-full p-1 transition-all duration-500",
                    notifications.push ? "bg-gold" : "bg-dark2 border border-gold/20"
                  )}
                >
                  <motion.div animate={{ x: notifications.push ? 24 : 0 }} className={cn("w-4 h-4 rounded-full", notifications.push ? "bg-dark" : "bg-gold/40")} />
                </button>
              </div>

              <div className="flex items-center justify-between">
                <div>
                  <h4 className="text-white text-sm font-bold uppercase tracking-widest">Executive Weekly Briefing</h4>
                  <p className="text-muted text-[10px] mt-1">Consolidated intelligence report delivered every Monday.</p>
                </div>
                <button 
                  onClick={() => toggleSwitch('weekly', setNotifications)}
                  className={cn(
                    "w-12 h-6 rounded-full p-1 transition-all duration-500",
                    notifications.weekly ? "bg-gold" : "bg-dark2 border border-gold/20"
                  )}
                >
                  <motion.div animate={{ x: notifications.weekly ? 24 : 0 }} className={cn("w-4 h-4 rounded-full", notifications.weekly ? "bg-dark" : "bg-gold/40")} />
                </button>
              </div>
            </div>
          </section>

          {/* Actions */}
          <div className="pt-12 border-t border-gold/10 flex flex-col sm:flex-row justify-end gap-6">
            <button 
              onClick={handleDiscard}
              className="luxury-button-outline py-4 px-10 flex items-center justify-center gap-3"
            >
              <RotateCcw className="w-4 h-4" />
              <span className="text-[10px] font-bold uppercase tracking-widest">Discard Changes</span>
            </button>
            <button 
              onClick={handleSave}
              disabled={isSaving}
              className="luxury-button-primary py-4 px-12 flex items-center justify-center gap-3"
            >
              {isSaving ? <Loader2 className="w-4 h-4 animate-spin" /> : <Save className="w-4 h-4" />}
              <span className="text-[10px] font-bold uppercase tracking-widest">Seal Configuration</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
