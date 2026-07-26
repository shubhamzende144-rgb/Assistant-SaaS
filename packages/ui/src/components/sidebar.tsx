import React from 'react';

export interface SidebarItem {
  label: string;
  href: string;
  icon?: string;
  isActive?: boolean;
}

export interface SidebarProps {
  appName: string;
  items: SidebarItem[];
}

export const Sidebar: React.FC<SidebarProps> = ({ appName, items }) => {
  return (
    <div className="flex flex-col h-full p-4">
      <div className="text-xl font-black mb-8 px-2">{appName}</div>
      <nav className="flex-1 space-y-1">
        {items.map((item) => (
          <a
            key={item.href}
            href={item.href}
            className={`block px-3 py-2 rounded-md text-sm font-medium transition-colors ${
              item.isActive ? 'bg-primary text-primary-foreground' : 'hover:bg-accent'
            }`}
          >
            {item.label}
          </a>
        ))}
      </nav>
    </div>
  );
};
