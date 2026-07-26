export type MessageRole = 'user' | 'assistant' | 'system';

export interface CitationReference {
  documentId?: string;
  documentTitle?: string;
  sourceUrl?: string;
  pageNumber?: number;
  chunkId: string;
  relevanceScore: number;
  snippet: string;
}

export interface ChatMessage {
  id: string;
  sessionId: string;
  role: MessageRole;
  content: string;
  citations?: CitationReference[];
  tokensUsed?: number;
  latencyMs?: number;
  createdAt: string;
}

export interface ChatSession {
  id: string;
  studentId: string;
  collegeId: string;
  title: string;
  isArchived: boolean;
  messages: ChatMessage[];
  createdAt: string;
  updatedAt: string;
}
