
import { useEffect, useState } from "react";
import { Search, RefreshCw, Users } from "lucide-react";

import api from "../services/api";

import type {
  Student,
  StudentListResponse
} from "../types/student";

interface Props {
  refreshKey: number;
}

function StudentList({ refreshKey }: Props) {

  const [students, setStudents] = useState<Student[]>([]);
  const [total, setTotal] = useState(0);

  const [search, setSearch] = useState("");
  const [department, setDepartment] = useState("");
  const [division, setDivision] = useState("");

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {

    fetchStudents();

  }, [refreshKey, search, department, division]);

  async function fetchStudents() {

    try {

      setLoading(true);
      setError("");

      const response = await api.get<StudentListResponse>(
        "/api/students",
        {
          params: {
            search: search || undefined,
            department: department || undefined,
            division: division || undefined,
            skip: 0,
            limit: 100
          }
        }
      );

      setStudents(response.data.students);
      setTotal(response.data.total);

    } catch {

      setError("Unable to load registered students.");

    } finally {

      setLoading(false);

    }
  }

  return (

    <div className="panel student-list-panel">

      <div className="panel-heading">

        <div>
          <h2>Registered Students</h2>

          <p>
            View and manage enrolled students.
          </p>
        </div>

        <div className="heading-icon">
          <Users size={21} />
        </div>

      </div>

      <div className="student-toolbar">

        <div className="search-box">

          <Search size={18} />

          <input
            type="text"
            placeholder="Search name or roll number..."
            value={search}
            onChange={e => setSearch(e.target.value)}
          />

        </div>

        <select
          value={department}
          onChange={e => setDepartment(e.target.value)}
          aria-label="Filter by department"
        >

          <option value="">All Departments</option>

          <option value="Computer Engineering">
            Computer Engineering
          </option>

          <option value="Information Technology">
            Information Technology
          </option>

          <option value="Electronics Engineering">
            Electronics Engineering
          </option>

          <option value="Mechanical Engineering">
            Mechanical Engineering
          </option>

          <option value="Civil Engineering">
            Civil Engineering
          </option>

        </select>

        <select
          value={division}
          onChange={e => setDivision(e.target.value)}
          aria-label="Filter by division"
        >

          <option value="">All Divisions</option>
          <option value="A">Division A</option>
          <option value="B">Division B</option>
          <option value="C">Division C</option>

        </select>

        <button
          className="icon-button"
          onClick={fetchStudents}
          title="Refresh students"
        >
          <RefreshCw size={18} />
        </button>

      </div>

      <div className="student-count">
        <strong>{total}</strong> registered students
      </div>

      {error && (
        <div className="message error-message">
          {error}
        </div>
      )}

      {loading ? (

        <div className="empty-state">
          Loading students...
        </div>

      ) : students.length === 0 ? (

        <div className="empty-state">

          <Users size={35} />

          <strong>No students found</strong>

          <span>
            Register a student to see them here.
          </span>

        </div>

      ) : (

        <div className="table-wrapper">

          <table className="student-table">

            <thead>

              <tr>
                <th>Student</th>
                <th>Roll Number</th>
                <th>Department</th>
                <th>Year</th>
                <th>Division</th>
                <th>Enrollment</th>
              </tr>

            </thead>

            <tbody>

              {students.map(student => (

                <tr key={student.id}>

                  <td>

                    <div className="student-profile">

                      {student.photo_url ? (

                        <img
                          src={student.photo_url.startsWith("http")
                            ? student.photo_url
                            : `${import.meta.env.VITE_API_BASE_URL || "http://localhost:8000"}${student.photo_url}`}
                          alt={student.full_name}
                        />

                      ) : (

                        <div className="avatar-placeholder">
                          {student.full_name.charAt(0).toUpperCase()}
                        </div>

                      )}

                      <div>
                        <strong>{student.full_name}</strong>
                        <span>{student.email || "No email"}</span>
                      </div>

                    </div>

                  </td>

                  <td>{student.roll_number}</td>

                  <td>{student.department}</td>

                  <td>{student.academic_year}</td>

                  <td>
                    <span className="division-badge">
                      {student.division}
                    </span>
                  </td>

                  <td>
                    <span className="status-badge">
                      Face enrolled
                    </span>
                  </td>

                </tr>

              ))}

            </tbody>

          </table>

        </div>

      )}

    </div>

  );
}

export default StudentList;