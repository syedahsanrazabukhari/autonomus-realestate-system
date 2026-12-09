export default function Loading() {
  return (
    <div className="fixed inset-0 bg-dark flex items-center justify-center z-[100]">
      <div className="flex flex-col items-center gap-4">
        <div className="w-16 h-16 border-4 border-gold/20 border-t-gold rounded-full animate-spin" />
        <p className="font-heading text-gold text-xl tracking-widest animate-pulse">LUXEHOMES</p>
      </div>
    </div>
  );
}
