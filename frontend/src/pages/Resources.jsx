import { useEffect, useState } from "react";
import {
  getContactGates,
  getRemoteStands,
  getBuses,
} from "../api/api";
import Sidebar from "../components/Sidebar";
import "./Resources.css";

function Resources({ activePage, onNavigate, onLogout }) {
  const [gates, setGates] = useState([]);
  const [stands, setStands] = useState([]);
  const [buses, setBuses] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadResources() {
      try {
        const [gateData, standData, busData] = await Promise.all([
          getContactGates(),
          getRemoteStands(),
          getBuses(),
        ]);

        setGates(gateData);
        setStands(standData);
        setBuses(busData);
      } catch (error) {
        setError(error.message);
      } finally {
        setLoading(false);
      }
    }

    loadResources();
  }, []);

  return (
    <div className="app-layout">
      <Sidebar
        activePage={activePage}
        onNavigate={onNavigate}
        onLogout={onLogout}
      />

      <main className="dashboard resources-page">
        <div className="page-header">
          <div>
            <h1>Resources</h1>
            <p>Airport gates, remote stands and ramp buses</p>
          </div>
        </div>

        {loading && <p>Loading resources...</p>}

        {error && <p className="resource-error">{error}</p>}

        {!loading && !error && (
          <section className="resource-grid">
            <div className="card resource-card">
              <h2>Contact Gates</h2>
              <p>{gates.length} gates configured</p>

              <div className="resource-list">
                {gates.map((gate) => (
                  <div className="resource-item" key={gate.gate_code}>
                    <strong>{gate.gate_code}</strong>
                    <span>
                      {gate.aircraft_compatibility} ·{" "}
                      {gate.active ? "Active" : "Inactive"}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            <div className="card resource-card">
              <h2>Remote Stands</h2>
              <p>{stands.length} stands configured</p>

              <div className="resource-list">
                {stands.map((stand) => (
                  <div className="resource-item" key={stand.stand_code}>
                    <strong>{stand.stand_code}</strong>
                    <span>
                      {stand.aircraft_compatibility} ·{" "}
                      {stand.active ? "Active" : "Inactive"}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            <div className="card resource-card">
              <h2>Ramp Buses</h2>
              <p>{buses.length} buses configured</p>

              <div className="resource-list">
                {buses.map((bus) => (
                  <div className="resource-item" key={bus.bus_id}>
                    <strong>{bus.bus_id}</strong>
                    <span>
                      {bus.capacity} seats ·{" "}
                      {bus.active ? "Active" : "Inactive"}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          </section>
        )}
      </main>
    </div>
  );
}

export default Resources;