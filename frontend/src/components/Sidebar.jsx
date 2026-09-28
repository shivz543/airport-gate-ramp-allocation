function Sidebar({ activePage, onNavigate, onLogout }) {
  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <div className="brand-icon">✈</div>

        <div>
          <h2>Airport Ops</h2>
          <span>Ground Operations</span>
        </div>
      </div>

      <nav className="sidebar-nav">
        <button
          className={`nav-item ${activePage === "dashboard" ? "active" : ""}`}
          onClick={() => onNavigate("dashboard")}
        >
          <span>▦</span>
          Dashboard
        </button>

        <button
          className={`nav-item ${activePage === "flights" ? "active" : ""}`}
          onClick={() => onNavigate("flights")}
        >
          <span>◫</span>
          Flights
        </button>

        <button
          className="nav-item"
          onClick={() => onNavigate("resources")}
        >
          <span>▤</span>
          Resources
        </button>

        <button
          className="nav-item"
          onClick={() => onNavigate("admin")}
        >
          <span>⚙</span>
          Admin
        </button>
        <button
         className="nav-item"
         onClick={onLogout}
        >
          <span>↪</span>
        Logout
        </button>
      </nav>

      <div className="sidebar-footer">
        <div className="system-status">
          <span className="status-dot"></span>

          <div>
            <strong>System Online</strong>
            <span>Operations active</span>
          </div>
        </div>
      </div>
    </aside>
  );
}

export default Sidebar;