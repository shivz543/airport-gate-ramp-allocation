import Sidebar from "../components/Sidebar";
import "./Admin.css";

function Admin({ activePage, onNavigate, onLogout }) {
  return (
    <div className="app-layout">
      <Sidebar
        activePage={activePage}
        onNavigate={onNavigate}
        onLogout={onLogout}
      />

      <main className="dashboard admin-page">
        <div className="page-header">
          <div>
            <h1>Admin</h1>
            <p>System administration and session management</p>
          </div>
        </div>

        <section className="card admin-card">
          <h2>Administrator</h2>
          <p>You are currently signed in as an administrator.</p>

          <button className="logout-button" onClick={onLogout}>
            Logout
          </button>
        </section>
      </main>
    </div>
  );
}

export default Admin;