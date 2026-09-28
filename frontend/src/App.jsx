import { useState } from "react";
import Dashboard from "./pages/Dashboard";
import Flights from "./pages/Flights";
import Resources from "./pages/Resources";
import Login from "./pages/Login";
import Admin from "./pages/Admin";

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(
  Boolean(localStorage.getItem("access_token"))
);
  const [activePage, setActivePage] = useState("dashboard");
 if (!isAuthenticated) {
    return <Login onLogin={() => setIsAuthenticated(true)} />;
  }
  const handleLogout = () => {
  localStorage.removeItem("access_token");
  setIsAuthenticated(false);
};

  return (
    <>
      {activePage === "dashboard" && (
        <Dashboard
          activePage={activePage}
          onNavigate={setActivePage}
          onLogout={handleLogout}
        />
      )}

      {activePage === "flights" && (
        <Flights
          activePage={activePage}
          onNavigate={setActivePage}
          onLogout={handleLogout}
        />
      )}

      {activePage === "resources" && (
        <Resources
          activePage={activePage}
          onNavigate={setActivePage}
          onLogout={handleLogout}
        />
      )}

      {activePage === "admin" && (
        <Admin
          activePage={activePage}
          onNavigate={setActivePage}
          onLogout={handleLogout}
        />
      )}
    </> 
  );
}

export default App;