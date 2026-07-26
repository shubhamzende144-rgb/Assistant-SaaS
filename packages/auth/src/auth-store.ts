import { RoleType } from '@campus-ai/types';
import { parseJwtPayload } from './jwt';

export interface AuthState {
  accessToken: string | null;
  refreshToken: string | null;
  user: {
    id: string;
    email: string;
    firstName: string;
    lastName: string;
    collegeId: string;
    role: RoleType;
    permissions: string[];
    studentIdNumber?: string;
    department?: string;
  } | null;
  isAuthenticated: boolean;
}

const ACCESS_TOKEN_KEY = 'campus_ai_access_token';
const REFRESH_TOKEN_KEY = 'campus_ai_refresh_token';
const USER_KEY = 'campus_ai_user_data';

export const AuthStorage = {
  setTokens(accessToken: string, refreshToken: string, user: AuthState['user']) {
    if (typeof window === 'undefined') return;
    localStorage.setItem(ACCESS_TOKEN_KEY, accessToken);
    localStorage.setItem(REFRESH_TOKEN_KEY, refreshToken);
    localStorage.setItem(USER_KEY, JSON.stringify(user));
  },

  getAccessToken(): string | null {
    if (typeof window === 'undefined') return null;
    return localStorage.getItem(ACCESS_TOKEN_KEY);
  },

  getRefreshToken(): string | null {
    if (typeof window === 'undefined') return null;
    return localStorage.getItem(REFRESH_TOKEN_KEY);
  },

  getUser(): AuthState['user'] | null {
    if (typeof window === 'undefined') return null;
    const raw = localStorage.getItem(USER_KEY);
    if (!raw) return null;
    try {
      return JSON.parse(raw);
    } catch {
      return null;
    }
  },

  clear() {
    if (typeof window === 'undefined') return;
    localStorage.removeItem(ACCESS_TOKEN_KEY);
    localStorage.removeItem(REFRESH_TOKEN_KEY);
    localStorage.removeItem(USER_KEY);
  },

  isAuthenticated(): boolean {
    const token = this.getAccessToken();
    if (!token) return false;
    const decoded = parseJwtPayload(token);
    if (!decoded) return false;
    return decoded.exp * 1000 > Date.now();
  }
};
