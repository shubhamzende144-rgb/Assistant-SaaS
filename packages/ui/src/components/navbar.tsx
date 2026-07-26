import React from 'react';

export interface NavbarProps {
  title: string;
  userEmail?: string;
  onLogout?: () => void;
}

export const Navbar: React.FC<NavbarProps> = ({ title, userEmail, onLogout }) => {
  return (
    <div className="flex items-center justify-between w-full">
      <h1 className="text-lg font-bold">{title}</h1>
      <div className="flex items-center gap-4">
        {userEmail && <span className="text-sm text-muted-foreground">{userEmail}</span>}
        {onLogout && (
          <button onClick={onLogout} className="px-3 py-1.5 text-xs font-medium rounded border">
            Logout
          </button>
        )}
      </div>
    </div>
  );
};
