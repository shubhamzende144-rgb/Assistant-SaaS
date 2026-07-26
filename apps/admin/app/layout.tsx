import React from 'react';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'CampusAI - College Admin Portal',
  description: 'Manage students, document indexing, RAG knowledge bases, site sync, and connector settings.',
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
