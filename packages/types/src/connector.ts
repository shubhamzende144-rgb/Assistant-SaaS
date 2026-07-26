export type ConnectorType =
  | 'WEBSITE'
  | 'ERP'
  | 'LIBRARY'
  | 'EMAIL'
  | 'LMS'
  | 'DOCUMENT'
  | 'GOOGLE_DRIVE'
  | 'MS_365';

export type SyncStatus = 'IDLE' | 'SYNCING' | 'SUCCESS' | 'FAILED';

export interface ConnectorConfig {
  id: string;
  collegeId: string;
  connectorType: ConnectorType;
  name: string;
  baseUrl?: string;
  apiKey?: string;
  authCredentialsEncrypted?: string;
  syncIntervalHours: number;
  lastSyncAt?: string;
  status: SyncStatus;
  createdAt: string;
  updatedAt: string;
}

export interface ConnectorLog {
  id: string;
  connectorId: string;
  collegeId: string;
  status: SyncStatus;
  recordsSynced: number;
  errorMessage?: string;
  durationMs: number;
  createdAt: string;
}
