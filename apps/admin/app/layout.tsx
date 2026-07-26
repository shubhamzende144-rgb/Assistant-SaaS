import React from 'react';
import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'CampusAI - Admin Control Panel',
  description: 'Manage college AI knowledge base, documents, multi-tenant settings, and RAG analytics.',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="dark" suppressHydrationWarning>
      <body className="antialiased bg-slate-950 text-slate-100 font-sans min-h-screen" suppressHydrationWarning>
        {children}
      </body>
    </html>
  );
}
