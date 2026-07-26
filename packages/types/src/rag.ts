export type FileExtension =
  | 'pdf'
  | 'docx'
  | 'xlsx'
  | 'csv'
  | 'txt'
  | 'pptx'
  | 'html'
  | 'md';

export interface DocumentChunk {
  id: string;
  documentId: string;
  collegeId: string;
  chunkIndex: number;
  content: string;
  tokenCount: number;
  vectorId?: string;
  metadata: Record<string, unknown>;
  createdAt: string;
}

export interface DocumentRecord {
  id: string;
  collegeId: string;
  title: string;
  fileExtension: FileExtension;
  fileSizeBytes: number;
  filePath: string;
  chunkCount: number;
  isIndexed: boolean;
  uploadedByUserId: string;
  createdAt: string;
  updatedAt: string;
}
