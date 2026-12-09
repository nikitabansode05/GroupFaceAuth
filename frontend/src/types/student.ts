
export interface Student {
  id: number;
  full_name: string;
  roll_number: string;
  email: string | null;
  department: string;
  academic_year: number;
  division: string;
  is_active: boolean;
  created_at: string;
  photo_url: string | null;
}

export interface StudentListResponse {
  total: number;
  students: Student[];
}

export interface RegistrationResponse {
  message: string;
  student: Student;
}