import React, { useEffect, useState } from 'react';
import { AuthStorage } from '@campus-ai/auth';
import { RoleType } from '@campus-ai/types';

export interface ProtectedRouteProps {
  children: React.ReactNode;
  allowedRoles?: RoleType[];
  loginUrl?: string;
}

export const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  allowedRoles,
  loginUrl = '/login',
}) => {
  const [isAuthorized, setIsAuthorized] = useState<boolean | null>(null);

  useEffect(() => {
    const isAuth = AuthStorage.isAuthenticated();
    const user = AuthStorage.getUser();

    if (!isAuth || !user) {
      setIsAuthorized(false);
      window.location.href = loginUrl;
      return;
    }

    if (allowedRoles && allowedRoles.length > 0 && !allowedRoles.includes(user.role)) {
      setIsAuthorized(false);
      window.location.href = loginUrl;
      return;
    }

    setIsAuthorized(true);
  }, [allowedRoles, loginUrl]);

  if (isAuthorized === null) {
    return (
      <div className="flex h-screen w-full items-center justify-center bg-background text-foreground">
        <div className="flex flex-col items-center gap-3">
          <div className="h-8 w-8 animate-spin rounded-full border-4 border-indigo-600 border-t-transparent" />
          <p className="text-sm font-medium text-muted-foreground">Validating institutional session...</p>
        </div>
      </div>
    );
  }

  if (!isAuthorized) {
    return null;
  }

  return <>{children}</>;
};
