export interface SDKConfig {
  baseUrl: string;
  getToken?: () => string | null;
}

export class CampusAIClient {
  private baseUrl: string;
  private getToken?: () => string | null;

  constructor(config: SDKConfig) {
    this.baseUrl = config.baseUrl;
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
      const errorData = await response.json().catch(() => ({ message: 'API Request failed' }));
      throw new Error(errorData.message || `HTTP error ${response.status}`);
    }

    return response.json();
  }

  // Auth endpoints
  async login(credentials: Record<string, unknown>) {
    return this.request('/auth/login', { method: 'POST', body: JSON.stringify(credentials) });
  }

  // Student Chat endpoints
  async sendChatMessage(sessionId: string, message: string) {
    return this.request('/chat/message', {
      method: 'POST',
      body: JSON.stringify({ sessionId, message }),
    });
  }

  // Document management endpoints
  async listDocuments() {
    return this.request('/documents');
  }
}
