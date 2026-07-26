import React from 'react';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'CampusAI - Student Portal',
  description: 'AI-assisted portal for students: RAG chat, ERP connections, library books, timetable, attendance.',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="antialiased bg-background text-foreground font-sans min-h-screen">
        {children}
      </body>
    </html>
  );
}
