import React from 'react';

export interface LayoutProps {
  children: React.ReactNode;
  sidebar?: React.ReactNode;
  navbar?: React.ReactNode;
}

export const DashboardLayout: React.FC<LayoutProps> = ({ children, sidebar, navbar }) => {
  return (
    <div className="flex h-screen w-full bg-background text-foreground overflow-hidden">
      {sidebar && <aside className="w-64 border-r bg-card">{sidebar}</aside>}
      <div className="flex flex-col flex-1 overflow-hidden">
        {navbar && <header className="h-16 border-b px-6 flex items-center justify-between">{navbar}</header>}
        <main className="flex-1 overflow-y-auto p-6">{children}</main>
      </div>
    </div>
  );
};
