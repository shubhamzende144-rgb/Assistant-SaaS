import React from 'react';

export interface CardProps {
  title?: string;
  description?: string;
  children: React.ReactNode;
  footer?: React.ReactNode;
}

export const Card: React.FC<CardProps> = ({ title, description, children, footer }) => {
  return (
    <div className="border rounded-xl p-6 bg-card text-card-foreground shadow-sm">
      {title && <h3 className="text-lg font-semibold tracking-tight">{title}</h3>}
      {description && <p className="text-sm text-muted-foreground mt-1 mb-4">{description}</p>}
      <div>{children}</div>
      {footer && <div className="mt-4 border-t pt-4">{footer}</div>}
    </div>
  );
};
