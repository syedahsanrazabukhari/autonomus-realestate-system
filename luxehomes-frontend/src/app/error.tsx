'use client';

import { useEffect } from 'react';

export default function Error({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  useEffect(() => {
    console.error(error);
  }, [error]);

  return (
    <div className="min-h-screen bg-dark flex items-center justify-center p-4">
      <div className="max-w-md w-full luxury-glass p-8 rounded-2xl text-center">
        <h2 className="text-3xl font-heading text-gold mb-4">Something went wrong</h2>
        <p className="text-muted mb-8">We encountered an unexpected error. Our team has been notified.</p>
        <button
          onClick={() => reset()}
          className="luxury-button-primary w-full"
        >
          Try again
        </button>
      </div>
    </div>
  );
}
