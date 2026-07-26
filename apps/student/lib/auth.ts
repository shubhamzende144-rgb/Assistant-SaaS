import api from './api';

export interface UserProfile {
  id: string;
  full_name: string;
  email: string;
  role: string;
  college_id: string;
  college_name?: string | null;
  college_slug?: string | null;
  email_verified: boolean;
  last_login?: string | null;
}

export interface AuthTokenResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

const ACCESS_TOKEN_KEY = 'campus_ai_access_token';
const REFRESH_TOKEN_KEY = 'campus_ai_refresh_token';

export const getToken = (): string | null => {
  if (typeof window !== 'undefined') {
    return localStorage.getItem(ACCESS_TOKEN_KEY);
  }
  return null;
};

export const storeToken = (accessToken: string, refreshToken?: string): void => {
  if (typeof window !== 'undefined') {
    localStorage.setItem(ACCESS_TOKEN_KEY, accessToken);
    if (refreshToken) {
      localStorage.setItem(REFRESH_TOKEN_KEY, refreshToken);
    }
  }
};

export const removeToken = (): void => {
  if (typeof window !== 'undefined') {
    localStorage.removeItem(ACCESS_TOKEN_KEY);
    localStorage.removeItem(REFRESH_TOKEN_KEY);
  }
};

export const login = async (email: string, password: string): Promise<AuthTokenResponse> => {
  const response = await api.post<AuthTokenResponse>('/auth/login', { email, password });
  const data = response.data;
  storeToken(data.access_token, data.refresh_token);
  return data;
};

export const getCurrentUser = async (): Promise<UserProfile> => {
  const response = await api.get<UserProfile>('/auth/me');
  return response.data;
};

export const logout = (): void => {
  removeToken();
};
