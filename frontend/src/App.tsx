
import { useEffect, useState } from "react";
import api from "./services/api";

interface HealthResponse {
  status: string;
  application?: string;
  database?: string;
}

function App() {
  const [backendStatus, setBackendStatus] =
    useState("Checking...");

  const [databaseStatus, setDatabaseStatus] =
    useState("Checking...");

  useEffect(() => {
    checkBackend();
    checkDatabase();
  }, []);

  async function checkBackend() {
    try {
      const response = await api.get<HealthResponse>("/health");

      setBackendStatus(response.data.status);
    } catch {
      setBackendStatus("Disconnected");
    }
  }

  async function checkDatabase() {
    try {
      const response = await api.get<HealthResponse>("/health/db");

      setDatabaseStatus(response.data.status);
    } catch {
      setDatabaseStatus("Disconnected");
    }
  }

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h1>GroupFace</h1>

      <p>Group Face Authentication and Attendance System</p>

      <h2>System Status</h2>

      <div>
        <p>Backend: {backendStatus}</p>

        <p>Database: {databaseStatus}</p>
      </div>
    </div>
  );
}

export default App;
