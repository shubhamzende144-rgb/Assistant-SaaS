export type RoleType = 'STUDENT' | 'COLLEGE_ADMIN' | 'FACULTY' | 'SUPER_ADMIN';

export interface UserPermission {
  id: string;
  name: string;
  code: string;
  description?: string;
}

export interface UserRole {
  id: string;
  name: string;
  roleType: RoleType;
  permissions: UserPermission[];
}

export interface BaseUser {
  id: string;
  email: string;
  firstName: string;
  lastName: string;
  collegeId: string;
  role: RoleType;
  isActive: boolean;
  createdAt: string;
  updatedAt: string;
}

export interface StudentProfile extends BaseUser {
  role: 'STUDENT';
  studentIdNumber: string;
  department: string;
  enrollmentYear: number;
  semester: number;
}

export interface AdminProfile extends BaseUser {
  role: 'COLLEGE_ADMIN' | 'FACULTY';
  department?: string;
  title?: string;
}

export interface SuperAdminProfile extends BaseUser {
  role: 'SUPER_ADMIN';
  isGlobalSuperAdmin: boolean;
}
