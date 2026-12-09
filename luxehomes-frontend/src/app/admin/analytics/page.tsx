'use client';

import { useEffect, useState } from 'react';
import { 
  AreaChart, 
  Area, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer,
  BarChart,
  Bar,
  Cell,
  PieChart,
  Pie
} from 'recharts';
import { Eye, Download, Calendar, ChevronDown, CheckCircle2, Loader2 } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { cn } from '@/lib/utils';
import { leadService, Lead } from '@/services/leadService';

// Mock data generator for different ranges
const generateData = (range: string) => {
  const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul'];
  const multiplier = range === '7 days' ? 0.3 : range === '90 days' ? 2.5 : 1;
  return months.map(m => ({
    name: m,
    leads: Math.floor(Math.random() * 50 * multiplier) + 20,
    views: Math.floor(Math.random() * 2000 * multiplier) + 1000,
    revenue: Math.floor(Math.random() * 5000 * multiplier) + 2000
  }));
};

const COLORS = ['#C9A96E', '#E8D5B0', '#1A1A2E', '#7A7A8C'];

export default function AnalyticsPage() {
  const [leads, setLeads] = useState<Lead[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [dateRange, setDateRange] = useState('30 days');
  const [isRangeOpen, setIsRangeOpen] = useState(false);
  const [chartData, setChartData] = useState(generateData('30 days'));
  const [isExporting, setIsExporting] = useState(false);
  const [notification, setNotification] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const data = await leadService.getAll();
        setLeads(Array.isArray(data) ? data : []);
      } catch (error) {
        console.error('Failed to fetch analytics data:', error);
        setLeads([]);
      } finally {
        setIsLoading(false);
      }
    };
    fetchData();
  }, []);

  const handleRangeChange = (range: string) => {
    setDateRange(range);
    setIsRangeOpen(false);
    setIsLoading(true);
    // Simulate loading new data
    setTimeout(() => {
      setChartData(generateData(range));
      setIsLoading(false);
    }, 800);
  };

  const handleExport = async () => {
    setIsExporting(true);
    await new Promise(r => setTimeout(r, 2000));
    setIsExporting(false);
    setNotification('Market Intelligence Report exported successfully.');
    setTimeout(() => setNotification(null), 4000);
  };

  if (isLoading && leads.length === 0) return (
    <div className="min-h-screen flex items-center justify-center bg-dark">
      <div className="w-16 h-16 border-4 border-gold border-t-transparent rounded-full animate-spin" />
    </div>
  );

  return (
    <div className="space-y-12 pb-12">
      <AnimatePresence>
        {notification && (
          <motion.div initial={{ opacity: 0, y: -20 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -20 }} className="fixed top-12 right-12 z-[100] bg-gold/10 border border-gold/20 px-6 py-4 rounded-2xl flex items-center gap-3 text-gold">
            <CheckCircle2 className="w-5 h-5" />
            <span className="text-xs font-bold uppercase tracking-widest">{notification}</span>
          </motion.div>
        )}
      </AnimatePresence>

      <header className="flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div>
          <span className="text-gold uppercase tracking-[0.4em] text-[10px] font-bold mb-3 block italic">Strategic Data Hub</span>
          <h1 className="text-4xl md:text-6xl font-heading text-white tracking-tight">Market <span className="italic text-lgold">Intelligence</span></h1>
        </div>
        <div className="flex gap-4">
          <div className="relative">
            <button 
              onClick={() => setIsRangeOpen(!isRangeOpen)}
              className="luxury-button-outline py-3 px-6 flex items-center gap-3 min-w-[160px] justify-between"
            >
              <div className="flex items-center gap-2">
                <Calendar className="w-4 h-4 text-gold" />
                <span className="text-[10px] font-bold uppercase tracking-widest">Last {dateRange}</span>
              </div>
              <ChevronDown className={cn("w-4 h-4 transition-transform", isRangeOpen && "rotate-180")} />
            </button>
            
            <AnimatePresence>
              {isRangeOpen && (
                <motion.div 
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: 10 }}
                  className="absolute right-0 mt-3 w-48 bg-dark2 border border-gold/20 rounded-2xl p-2 z-50 shadow-2xl backdrop-blur-xl"
                >
                  {['7 days', '30 days', '90 days', 'Yearly'].map((range) => (
                    <button 
                      key={range}
                      onClick={() => handleRangeChange(range)}
                      className={cn(
                        "w-full text-left px-4 py-3 rounded-xl text-[10px] font-bold uppercase tracking-widest transition-all",
                        dateRange === range ? "bg-gold text-dark" : "text-muted hover:bg-gold/5 hover:text-gold"
                      )}
                    >
                      Last {range}
                    </button>
                  ))}
                </motion.div>
              )}
            </AnimatePresence>
          </div>

          <button 
            onClick={handleExport}
            disabled={isExporting}
            className="luxury-button-primary py-3 px-8 flex items-center gap-3"
          >
            {isExporting ? <Loader2 className="w-4 h-4 animate-spin" /> : <Download className="w-4 h-4" />}
            <span className="text-[10px] font-bold uppercase tracking-widest">Export Report</span>
          </button>
        </div>
      </header>

      {/* Main Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 relative">
        {isLoading && (
          <div className="absolute inset-0 z-10 bg-dark/40 backdrop-blur-[2px] flex items-center justify-center rounded-3xl">
            <Loader2 className="w-8 h-8 text-gold animate-spin" />
          </div>
        )}
        
        <div className="luxury-glass p-10 rounded-[2.5rem] border border-gold/10">
          <div className="flex items-center justify-between mb-10">
            <div>
              <h3 className="text-2xl font-heading text-white">Lead Generation</h3>
              <p className="text-muted text-[10px] uppercase tracking-widest mt-1 font-bold">Acquisition velocity</p>
            </div>
            <div className="text-right">
              <span className="text-3xl text-gold font-heading">+15.2%</span>
            </div>
          </div>
          <div className="h-[350px] w-full">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={chartData}>
                <defs>
                  <linearGradient id="colorLeads" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#C9A96E" stopOpacity={0.3}/>
                    <stop offset="95%" stopColor="#C9A96E" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#C9A96E" opacity={0.05} vertical={false} />
                <XAxis dataKey="name" stroke="#7A7A8C" fontSize={10} tickLine={false} axisLine={false} dy={15} />
                <YAxis hide />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#0F0F1A', border: '1px solid rgba(201, 169, 110, 0.2)', borderRadius: '16px', padding: '12px' }}
                  itemStyle={{ color: '#C9A96E', fontSize: '11px', fontWeight: 'bold', textTransform: 'uppercase' }}
                />
                <Area type="monotone" dataKey="leads" stroke="#C9A96E" strokeWidth={3} fillOpacity={1} fill="url(#colorLeads)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="luxury-glass p-10 rounded-[2.5rem] border border-gold/10">
          <div className="flex items-center justify-between mb-10">
            <div>
              <h3 className="text-2xl font-heading text-white">Asset Engagement</h3>
              <p className="text-muted text-[10px] uppercase tracking-widest mt-1 font-bold">Property view metrics</p>
            </div>
            <Eye className="w-6 h-6 text-gold/40" />
          </div>
          <div className="h-[350px] w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#C9A96E" opacity={0.05} vertical={false} />
                <XAxis dataKey="name" stroke="#7A7A8C" fontSize={10} tickLine={false} axisLine={false} dy={15} />
                <YAxis hide />
                <Tooltip 
                  cursor={{ fill: 'rgba(201, 169, 110, 0.05)' }}
                  contentStyle={{ backgroundColor: '#0F0F1A', border: '1px solid rgba(201, 169, 110, 0.2)', borderRadius: '16px' }}
                />
                <Bar dataKey="views" fill="#C9A96E" radius={[6, 6, 0, 0]} barSize={24} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-1 luxury-glass p-10 rounded-[2.5rem] border border-gold/10">
          <h3 className="text-xl font-heading text-white mb-10">Regional Dominance</h3>
          <div className="h-[280px] w-full relative">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={[
                    { name: 'Malibu', value: 450 },
                    { name: 'Swiss Alps', value: 320 },
                    { name: 'Dubai', value: 280 },
                    { name: 'London', value: 150 },
                  ]}
                  cx="50%" cy="50%" innerRadius={70} outerRadius={95} paddingAngle={8} dataKey="value"
                >
                  {COLORS.map((color, i) => <Cell key={i} fill={color} stroke="none" />)}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
            <div className="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">
              <span className="text-3xl font-heading text-white">72%</span>
              <span className="text-[8px] text-gold uppercase tracking-[0.3em] font-bold">Top Markets</span>
            </div>
          </div>
          <div className="space-y-5 mt-8">
            {['Malibu', 'Swiss Alps', 'Dubai', 'London'].map((city, i) => (
              <div key={city} className="flex items-center justify-between text-[10px] font-bold uppercase tracking-widest">
                <div className="flex items-center gap-3">
                  <div className="w-2 h-2 rounded-full" style={{ backgroundColor: COLORS[i] }} />
                  <span className="text-cream/70">{city}</span>
                </div>
                <span className="text-gold">{(45 - i*10)}%</span>
              </div>
            ))}
          </div>
        </div>

        <div className="lg:col-span-2 luxury-glass p-10 rounded-[2.5rem] border border-gold/10">
          <h3 className="text-xl font-heading text-white mb-10">Performance Benchmarks</h3>
          <div className="space-y-10">
            {[
              { label: 'Global Portfolio Sync', value: '98.4%', target: 'Sync Active', color: 'bg-gold' },
              { label: 'AI Concierge Precision', value: '94.2%', target: 'High Fidelity', color: 'bg-lgold' },
              { label: 'Lead Conversion Index', value: '4.8%', target: '+1.2% vs target', color: 'bg-gold' },
              { label: 'Predictive ROI Analysis', value: 'Compiling', target: 'ETA 2h', color: 'bg-gold/20' },
            ].map((stat) => (
              <div key={stat.label}>
                <div className="flex justify-between items-end mb-4">
                  <div>
                    <span className="text-[10px] uppercase tracking-[0.3em] font-bold text-gold">{stat.label}</span>
                    <h4 className="text-2xl text-white font-heading mt-1">{stat.value}</h4>
                  </div>
                  <span className="text-[9px] text-muted uppercase font-bold tracking-widest bg-dark/50 px-3 py-1.5 rounded-full border border-gold/5">{stat.target}</span>
                </div>
                <div className="h-1.5 w-full bg-dark rounded-full overflow-hidden border border-gold/5 p-0.5">
                  <motion.div 
                    initial={{ width: 0 }}
                    whileInView={{ width: stat.value.includes('%') ? stat.value : '20%' }}
                    transition={{ duration: 2, ease: "circOut" }}
                    className={cn("h-full rounded-full shadow-[0_0_10px_rgba(201,169,110,0.5)]", stat.color)}
                  />
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
