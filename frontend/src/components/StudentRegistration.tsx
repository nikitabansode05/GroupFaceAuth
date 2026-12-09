
import { useState, type ChangeEvent, type FormEvent } from "react";
import { Upload, UserPlus, X, LoaderCircle } from "lucide-react";

import api from "../services/api";

import type { RegistrationResponse } from "../types/student";

interface Props {
  onRegistered: () => void;
}

function StudentRegistration({ onRegistered }: Props) {

  const [fullName, setFullName] = useState("");
  const [rollNumber, setRollNumber] = useState("");
  const [email, setEmail] = useState("");
  const [department, setDepartment] = useState("Computer Engineering");
  const [academicYear, setAcademicYear] = useState("1");
  const [division, setDivision] = useState("A");

  const [photo, setPhoto] = useState<File | null>(null);
  const [preview, setPreview] = useState("");

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  function handlePhotoChange(
    event: ChangeEvent<HTMLInputElement>
  ) {

    const file = event.target.files?.[0];

    if (!file) return;

    setError("");
    setSuccess("");

    if (!["image/jpeg", "image/png"].includes(file.type)) {
      setError("Only JPG and PNG photographs are allowed.");
      event.target.value = "";
      return;
    }

    if (file.size > 5 * 1024 * 1024) {
      setError("Photograph must be smaller than 5 MB.");
      event.target.value = "";
      return;
    }

    if (preview) {
      URL.revokeObjectURL(preview);
    }

    setPhoto(file);
    setPreview(URL.createObjectURL(file));
  }

  function clearPhoto() {

    if (preview) {
      URL.revokeObjectURL(preview);
    }

    setPhoto(null);
    setPreview("");
  }

  async function handleSubmit(
    event: FormEvent<HTMLFormElement>
  ) {

    event.preventDefault();

    setError("");
    setSuccess("");

    if (!photo) {
      setError("Please upload a student photograph.");
      return;
    }

    const formData = new FormData();

    formData.append("full_name", fullName.trim());
    formData.append("roll_number", rollNumber.trim());
    formData.append("email", email.trim());
    formData.append("department", department);
    formData.append("academic_year", academicYear);
    formData.append("division", division);
    formData.append("photo", photo);

    try {

      setLoading(true);

      const response = await api.post<RegistrationResponse>(
        "/api/students/register",
        formData
      );

      setSuccess(response.data.message);

      setFullName("");
      setRollNumber("");
      setEmail("");
      setDepartment("Computer Engineering");
      setAcademicYear("1");
      setDivision("A");

      clearPhoto();

      // Refresh student dashboard
      onRegistered();

    } catch (err: unknown) {

      if (
        typeof err === "object" &&
        err !== null &&
        "response" in err
      ) {

        const axiosError = err as {
          response?: {
            data?: {
              detail?: string;
            };
          };
        };

        setError(
          axiosError.response?.data?.detail ||
          "Student registration failed."
        );

      } else {

        setError("Unable to connect to GroupFace backend.");

      }

    } finally {

      setLoading(false);

    }
  }

  return (

    <div className="panel registration-panel">

      <div className="panel-heading">

        <div>
          <h2>Register Student</h2>

          <p>
            Add student details and enroll their face.
          </p>
        </div>

        <div className="heading-icon">
          <UserPlus size={21} />
        </div>

      </div>

      <form onSubmit={handleSubmit}>

        <div className="form-grid">

          <div className="form-group">

            <label>Full Name *</label>

            <input
              type="text"
              placeholder="Enter student name"
              value={fullName}
              onChange={e => setFullName(e.target.value)}
              maxLength={120}
              required
            />

          </div>

          <div className="form-group">

            <label>Roll Number *</label>

            <input
              type="text"
              placeholder="Enter roll number"
              value={rollNumber}
              onChange={e => setRollNumber(e.target.value)}
              maxLength={50}
              required
            />

          </div>

          <div className="form-group">

            <label>Email</label>

            <input
              type="email"
              placeholder="student@example.com"
              value={email}
              onChange={e => setEmail(e.target.value)}
            />

          </div>

          <div className="form-group">

            <label>Department *</label>

            <select
              value={department}
              onChange={e => setDepartment(e.target.value)}
              required
            >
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

          </div>

          <div className="form-group">

            <label>Academic Year *</label>

            <select
              value={academicYear}
              onChange={e => setAcademicYear(e.target.value)}
              required
            >
              <option value="1">First Year</option>
              <option value="2">Second Year</option>
              <option value="3">Third Year</option>
              <option value="4">Fourth Year</option>
            </select>

          </div>

          <div className="form-group">

            <label>Division *</label>

            <select
              value={division}
              onChange={e => setDivision(e.target.value)}
              required
            >
              <option value="A">Division A</option>
              <option value="B">Division B</option>
              <option value="C">Division C</option>
            </select>

          </div>

        </div>

        <div className="form-group photo-group">

          <label>Student Photograph *</label>

          {!preview ? (

            <label className="upload-box">

              <Upload size={30} />

              <strong>Upload Student Photograph</strong>

              <span>
                JPG or PNG · Maximum 5 MB
              </span>

              <input
                type="file"
                accept="image/jpeg,image/png"
                onChange={handlePhotoChange}
                hidden
              />

            </label>

          ) : (

            <div className="photo-preview">

              <img src={preview} alt="Student preview" />

              <div>
                <strong>{photo?.name}</strong>
                <span>Photograph selected</span>
              </div>

              <button
                type="button"
                className="remove-photo"
                onClick={clearPhoto}
                aria-label="Remove photograph"
              >
                <X size={18} />
              </button>

            </div>

          )}

        </div>

        {error && (
          <div className="message error-message">
            {error}
          </div>
        )}

        {success && (
          <div className="message success-message">
            {success}
          </div>
        )}

        <button
          type="submit"
          className="primary-button"
          disabled={loading}
        >

          {loading ? (
            <>
              <LoaderCircle className="spin" size={18} />
              Processing Face...
            </>
          ) : (
            <>
              <UserPlus size={18} />
              Register Student
            </>
          )}

        </button>

      </form>

    </div>

  );
}

export default StudentRegistration;