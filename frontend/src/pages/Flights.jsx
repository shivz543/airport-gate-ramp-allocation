import { useEffect, useState } from "react";
import { getFlights } from "../api/api";
import Sidebar from "../components/Sidebar";
import "./Flights.css";

function Flights({ activePage, onNavigate, onLogout }) {
  const [flights, setFlights] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadFlights() {
      try {
        const data = await getFlights();
        setFlights(data);
      } catch (error) {
        console.error("Failed to load flights:", error);
      } finally {
        setLoading(false);
      }
    }

    loadFlights();
  }, []);

  return (
    <div className="app-layout">
     <Sidebar
       activePage={activePage}
       onNavigate={onNavigate}
       onLogout={onLogout}
    />
    <main className="flights-page">
      <div className="page-header">
        <div>
          <h1>Flights</h1>
          <p>View flight and stand allocation status</p>
        </div>
      </div>

      <section className="card">
        {loading ? (
          <p>Loading flights...</p>
        ) : flights.length === 0 ? (
          <p>No flights found.</p>
        ) : (
          <div className="table-wrapper">
            <table className="flights-table">
              <thead>
                <tr>
                  <th>Flight</th>
                  <th>Aircraft</th>
                  <th>Type</th>
                  <th>Passengers</th>
                  <th>Stand</th>
                  <th>Status</th>
                </tr>
              </thead>

              <tbody>
                {flights.map((flight) => (
                  <tr key={flight.id}>
                    <td>{flight.flight_number}</td>
                    <td>{flight.aircraft_code}</td>
                    <td>{flight.flight_type}</td>
                    <td>{flight.passenger_count}</td>
                    <td>{flight.allocated_stand || "-"}</td>
                    <td>
                      <span className="status-badge">
                        {flight.allocation_status}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </main>
    </div>
  );
}

export default Flights;