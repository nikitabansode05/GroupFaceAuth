
import { useState } from "react";

import {
  Users,
  ScanFace,
  GraduationCap,
  Activity
} from "lucide-react";

import StudentRegistration from "../components/StudentRegistration";
import StudentList from "../components/StudentList";

function Dashboard() {

  const [refreshKey, setRefreshKey] = useState(0);

  function handleStudentRegistered() {

    setRefreshKey(previous => previous + 1);

  }

  return (

    <div className="dashboard">

      {/* Header */}

      <header className="dashboard-header">

        <div className="brand">

          <div className="brand-icon">
            <ScanFace size={27} />
          </div>

          <div>
            <h1>GroupFace</h1>

            <span>
              Group Face Authentication System
            </span>
          </div>

        </div>

        <div className="system-indicator">
          <span className="online-dot"></span>
          System Active
        </div>

      </header>

      {/* Main Content */}

      <main className="dashboard-content">

        <section className="welcome-section">

          <div>
            <p className="eyebrow">STUDENT MANAGEMENT</p>

            <h2>Student Dashboard</h2>

            <p>
              Register students and manage face enrollment.
            </p>
          </div>

        </section>

        {/* Statistics */}

        <section className="stats-grid">

          <div className="stat-card">

            <div className="stat-icon orange">
              <Users size={23} />
            </div>

            <div>
              <span>Student Management</span>
              <strong>Registration</strong>
              <small>Individual enrollment</small>
            </div>

          </div>

          <div className="stat-card">

            <div className="stat-icon blue">
              <ScanFace size={23} />
            </div>

            <div>
              <span>Recognition Engine</span>
              <strong>YuNet + SFace</strong>
              <small>Face enrollment enabled</small>
            </div>

          </div>

          <div className="stat-card">

            <div className="stat-icon purple">
              <GraduationCap size={23} />
            </div>

            <div>
              <span>Academic Records</span>
              <strong>PostgreSQL</strong>
              <small>Student database connected</small>
            </div>

          </div>

          <div className="stat-card">

            <div className="stat-icon green">
              <Activity size={23} />
            </div>

            <div>
              <span>Project Status</span>
              <strong>Enrollment</strong>
              <small>Attendance module upcoming</small>
            </div>

          </div>

        </section>

        {/* Registration Form */}

        <section className="content-section">

          <StudentRegistration
            onRegistered={handleStudentRegistered}
          />

        </section>

        {/* Student List */}

        <section className="content-section">

          <StudentList
            refreshKey={refreshKey}
          />

        </section>

      </main>

      <footer className="dashboard-footer">

        GroupFace · Group Face Authentication and Attendance System

      </footer>

    </div>

  );
}

export default Dashboard;