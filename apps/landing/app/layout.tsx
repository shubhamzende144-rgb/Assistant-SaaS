import React from 'react';
import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'CampusAI - Enterprise AI Assistant Platform for Higher Education',
  description: 'Empower your institution with an isolated, RAG-powered AI assistant connected to your ERP, LMS, and campus knowledge base.',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="dark" suppressHydrationWarning>
      <body className="antialiased bg-slate-950 text-slate-100 font-sans min-h-screen" suppressHydrationWarning>
        <main>{children}</main>
      </body>
    </html>
  );
}
