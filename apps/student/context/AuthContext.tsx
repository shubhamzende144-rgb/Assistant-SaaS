'use client';

import React, { createContext, useState, useEffect, ReactNode } from 'react';
import { UserProfile, login as authLogin, logout as authLogout, getCurrentUser, getToken } from '../lib/auth';

export interface AuthContextType {
  user: UserProfile | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  isAuthenticated: boolean;
}

export const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  useEffect(() => {
    async function loadUserFromToken() {
      const token = getToken();
      if (!token) {
        setLoading(false);
        return;
      }

      try {
        const profile = await getCurrentUser();
        setUser(profile);
      } catch (err) {
        console.error('Failed to load user profile from token:', err);
        authLogout();
        setUser(null);
      } finally {
        setLoading(false);
      }
    }

    loadUserFromToken();
  }, []);

  const loginHandler = async (email: string, password: string) => {
    setLoading(true);
    try {
      await authLogin(email, password);
      const profile = await getCurrentUser();
      setUser(profile);
    } finally {
      setLoading(false);
    }
  };

  const logoutHandler = () => {
    authLogout();
    setUser(null);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        loading,
        login: loginHandler,
        logout: logoutHandler,
        isAuthenticated: !!user,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}
