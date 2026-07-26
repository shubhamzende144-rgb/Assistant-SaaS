import { BaseUser } from '@campus-ai/types';

export interface SDKConfig {
  baseUrl?: string;
  getToken?: () => string | null;
}

export interface UserProfile {
  id: string;
  email: string;
  firstName: string;
  lastName: string;
  collegeId: string;
  role: 'STUDENT' | 'COLLEGE_ADMIN' | 'FACULTY' | 'SUPER_ADMIN';
  permissions: string[];
  studentIdNumber?: string;
  department?: string;
}

export interface AuthResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  user_profile: UserProfile;
}

export class CampusAIClient {
  private baseUrl: string;
  private getToken?: () => string | null;

  constructor(config: SDKConfig = {}) {
    this.baseUrl = config.baseUrl || 'http://localhost:8000';
    this.getToken = config.getToken;
  }

  private async request<T>(path: string, options: RequestInit = {}): Promise<T> {
    const token = this.getToken ? this.getToken() : null;
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      ...(options.headers as Record<string, string>),
    };

    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }

    const response = await fetch(`${this.baseUrl}/api/v1${path}`, {
      ...options,
      headers,
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ detail: 'API request failed' }));
      throw new Error(errorData.detail || errorData.message || `HTTP error ${response.status}`);
    }

    return response.json();
  }

  // Authentication endpoints
  async login(payload: { email: string; password: string; portal_type?: string }): Promise<AuthResponse> {
    return this.request('/auth/login', {
      method: 'POST',
      body: JSON.stringify({
        email: payload.email,
        password: payload.password,
        portal_type: payload.portal_type || 'STUDENT',
      }),
    });
  }

  async registerStudent(payload: Record<string, unknown>): Promise<AuthResponse> {
    return this.request('/auth/register/student', {
      method: 'POST',
      body: JSON.stringify(payload),
    });
  }

  async registerAdmin(payload: Record<string, unknown>): Promise<AuthResponse> {
    return this.request('/auth/register/admin', {
      method: 'POST',
      body: JSON.stringify(payload),
    });
  }

  async refreshToken(refreshToken: string): Promise<AuthResponse> {
    return this.request('/auth/refresh', {
      method: 'POST',
      body: JSON.stringify({ refresh_token: refreshToken }),
    });
  }

  async logout(refreshToken: string): Promise<{ message: string }> {
    return this.request('/auth/logout', {
      method: 'POST',
      body: JSON.stringify({ refresh_token: refreshToken }),
    });
  }

  async getMe(): Promise<UserProfile> {
    return this.request('/auth/me');
  }

  async forgotPassword(email: string): Promise<{ message: string }> {
    return this.request('/auth/forgot-password', {
      method: 'POST',
      body: JSON.stringify({ email }),
    });
  }

  async resetPassword(token: string, newPassword: string): Promise<{ message: string }> {
    return this.request('/auth/reset-password', {
      method: 'POST',
      body: JSON.stringify({ token, new_password: newPassword }),
    });
  }

  // Chat & Document endpoints
  async sendChatMessage(sessionId: string, message: string) {
    return this.request('/chat/message', {
      method: 'POST',
      body: JSON.stringify({ sessionId, message }),
    });
  }

  async listDocuments() {
    return this.request('/documents');
  }
}
