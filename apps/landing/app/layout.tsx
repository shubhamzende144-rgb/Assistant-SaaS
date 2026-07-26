import React from 'react';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'CampusAI - Enterprise AI Assistant Platform for Higher Education',
  description: 'Empower your institution with an isolated, RAG-powered AI assistant connected to your ERP, LMS, and campus knowledge base.',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="antialiased bg-slate-950 text-slate-100 font-sans min-h-screen">
        <header className="border-b border-slate-800 px-8 py-4 flex justify-between items-center">
          <a href="/" className="text-xl font-bold bg-gradient-to-r from-blue-400 to-indigo-500 bg-clip-text text-transparent">
            CampusAI
          </a>
          <nav className="flex gap-6 text-sm text-slate-300">
            <a href="/features" className="hover:text-white">Features</a>
            <a href="/pricing" className="hover:text-white">Pricing</a>
            <a href="/about" className="hover:text-white">About</a>
            <a href="/contact" className="hover:text-white">Contact</a>
            <a href="/login" className="px-4 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white font-medium">Login</a>
          </nav>
        </header>
        <main>{children}</main>
      </body>
    </html>
  );
}
