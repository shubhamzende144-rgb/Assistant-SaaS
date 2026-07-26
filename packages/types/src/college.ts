export type SubscriptionTier = 'STARTER' | 'PROFESSIONAL' | 'ENTERPRISE';
export type SubscriptionStatus = 'ACTIVE' | 'TRIALING' | 'PAST_DUE' | 'CANCELED';

export interface CollegeSetting {
  id: string;
  collegeId: string;
  allowedDomains: string[];
  customBrandingLogoUrl?: string;
  primaryColorHex?: string;
  maxUploadSizeMb: number;
  enableErpSync: boolean;
  enableLmsSync: boolean;
  enableLibrarySync: boolean;
  vectorDbCollectionName: string;
}

export interface College {
  id: string;
  name: string;
  slug: string;
  domain: string;
  city: string;
  state: string;
  country: string;
  logoUrl?: string;
  isActive: boolean;
  subscriptionTier: SubscriptionTier;
  subscriptionStatus: SubscriptionStatus;
  settings?: CollegeSetting;
  createdAt: string;
  updatedAt: string;
}
