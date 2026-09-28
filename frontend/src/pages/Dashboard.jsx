import { useState } from "react";
import "./Dashboard.css";
import AllocationForm from "../components/AllocationForm";
import AllocationResult from "../components/AllocationResult";
import { createFlight, allocateFlight } from "../api/api";
import Sidebar from "../components/Sidebar";

function Dashboard({ activePage, onNavigate, onLogout }) {
  const [allocationResult, setAllocationResult] = useState(null);
  const [isAllocated, setIsAllocated] = useState(false);

 const handleSubmit = async (data) => {
  if (isAllocated) {
    return;
  }

  try {
    const flight = await createFlight(data);
    console.log("Flight created:", flight);

    const allocation = await allocateFlight(flight.id);
    console.log("Allocation result:", allocation);

    setAllocationResult(allocation);
    setIsAllocated(true);
  } catch (error) {
    console.error("Flight allocation failed:", error);
  }
};
  return (
  <div className="app-layout">
    <Sidebar
      activePage={activePage}
      onNavigate={onNavigate}
      onLogout={onLogout}
    />
    <main className="dashboard">
      <header className="dashboard-header">
  <div>
    <h1>Airport Operations</h1>
    <p>Gate & Ramp Bus Allocation</p>
  </div>

  <div className="header-status">
    <span className="status-dot"></span>
    <span>System Online</span>
  </div>
</header>
      <AllocationForm 
      onSubmit={handleSubmit}
      isAllocated={isAllocated}
       />
      <AllocationResult result={allocationResult} />
    </main>
  </div>
);
}

export default Dashboard;