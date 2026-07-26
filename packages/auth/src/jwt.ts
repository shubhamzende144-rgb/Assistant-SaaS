import { RoleType } from '@campus-ai/types';

export interface DecodedToken {
  sub: string; // user id
  email: string;
  collegeId: string;
  role: RoleType;
  permissions: string[];
  exp: number;
  iat: number;
}

export function parseJwtPayload(token: string): DecodedToken | null {
  try {
    const base64Url = token.split('.')[1];
    const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
    const jsonPayload = decodeURIComponent(
      atob(base64)
        .split('')
        .map((c) => '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2))
        .join('')
    );
    return JSON.parse(jsonPayload);
  } catch {
    return null;
  }
}
