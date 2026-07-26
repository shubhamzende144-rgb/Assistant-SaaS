import { RoleType } from '@campus-ai/types';

export const PERMISSIONS = {
  // Student Portal
  STUDENT_CHAT: 'student:chat',
  STUDENT_READ_TIMETABLE: 'student:read_timetable',
  STUDENT_READ_ATTENDANCE: 'student:read_attendance',
  STUDENT_MANAGE_CONNECTIONS: 'student:manage_connections',

  // Admin Portal
  ADMIN_MANAGE_STUDENTS: 'admin:manage_students',
  ADMIN_UPLOAD_DOCUMENTS: 'admin:upload_documents',
  ADMIN_SYNC_WEBSITE: 'admin:sync_website',
  ADMIN_MANAGE_CONNECTORS: 'admin:manage_connectors',
  ADMIN_VIEW_ANALYTICS: 'admin:view_analytics',

  // Super Admin Portal
  SUPER_MANAGE_COLLEGES: 'super:manage_colleges',
  SUPER_MANAGE_BILLING: 'super:manage_billing',
  SUPER_VIEW_METRICS: 'super:view_metrics',
} as const;

export const DEFAULT_ROLE_PERMISSIONS: Record<RoleType, string[]> = {
  STUDENT: [
    PERMISSIONS.STUDENT_CHAT,
    PERMISSIONS.STUDENT_READ_TIMETABLE,
    PERMISSIONS.STUDENT_READ_ATTENDANCE,
    PERMISSIONS.STUDENT_MANAGE_CONNECTIONS,
  ],
  COLLEGE_ADMIN: [
    PERMISSIONS.ADMIN_MANAGE_STUDENTS,
    PERMISSIONS.ADMIN_UPLOAD_DOCUMENTS,
    PERMISSIONS.ADMIN_SYNC_WEBSITE,
    PERMISSIONS.ADMIN_MANAGE_CONNECTORS,
    PERMISSIONS.ADMIN_VIEW_ANALYTICS,
  ],
  FACULTY: [
    PERMISSIONS.ADMIN_VIEW_ANALYTICS,
    PERMISSIONS.ADMIN_UPLOAD_DOCUMENTS,
  ],
  SUPER_ADMIN: Object.values(PERMISSIONS),
};

export function hasPermission(userPermissions: string[], requiredPermission: string): boolean {
  return userPermissions.includes(requiredPermission);
}
