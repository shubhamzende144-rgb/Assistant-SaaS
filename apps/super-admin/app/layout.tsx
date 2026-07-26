import React from 'react';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'CampusAI - Platform Super Admin',
  description: 'Global SaaS management, multi-tenant college provisioner, vector storage tracking, billing, & LLM monitoring.',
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
