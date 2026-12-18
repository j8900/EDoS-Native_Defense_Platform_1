import { Link } from 'react-router-dom';

const kpiCards = [
  {
    label: 'Est. Hourly Cost ($)',
    value: '$12.40',
    meta: '-4.2% vs Forecast',
  },
  {
    label: 'Cumulative Daily Cost ($)',
    value: '$297.60',
    meta: '65% of Daily Cap',
  },
  {
    label: 'Resource Efficiency',
    value: '88.4%',
    meta: 'Allocation Optimization: High',
  },
  {
    label: 'Active Alerts',
    value: '3',
    meta: '2 Warning / 1 Critical',
  },
];

const policyRows = [
  { service: 'web-api', target: 'CPU 75%', min: 1, max: 2, status: 'Restricted' },
  { service: 'gateway', target: 'CPU 65%', min: 1, max: 2, status: 'Restricted' },
  { service: 'event-collector', target: 'CPU 70%', min: 1, max: 3, status: 'Adaptive' },
  { service: 'billing-worker', target: 'CPU 60%', min: 1, max: 2, status: 'Stable' },
];

function Dashboard() {
  return (
    <div className="dashboard-shell">
      <aside className="sidebar">
        <div className="brand-row">
          <div className="brand-mark">EN</div>
          <div>
            <h1>EDoS Native</h1>
            <p>Defense Platform</p>
          </div>
        </div>

        <nav className="menu-list">
          <Link className="menu-item active" to="/dashboard">Dashboard</Link>
          <button className="menu-item" type="button">Policy Management</button>
          <button className="menu-item" type="button">Alert History</button>
          <button className="menu-item" type="button">Cost Analysis</button>
          <button className="menu-item" type="button">Settings</button>
        </nav>

        <div className="status-box">
          <span className="dot" />
          <div>
            <strong>System Operational</strong>
            <p>All control loops healthy</p>
          </div>
        </div>
      </aside>

      <div className="main-panel">
        <header className="topbar">
          <div>
            <p className="eyebrow">K8s EDoS Native Management</p>
            <h2>Dashboard</h2>
            <p className="policy">Current Policy: MaxReplicas = 2 (Restricted)</p>
          </div>
          <div className="mode-pill">EDoS Defense Mode: ON</div>
        </header>

        <main className="content-grid">
          <section className="kpi-grid">
            {kpiCards.map((card) => (
              <article className="card kpi" key={card.label}>
                <p className="kpi-label">{card.label}</p>
                <h3>{card.value}</h3>
                <p className="kpi-meta">{card.meta}</p>
              </article>
            ))}
          </section>

          <section className="card chart-card">
            <div className="card-head">
              <h3>Traffic vs Cost Analysis</h3>
              <p>Real-time correlation under active EDoS policy</p>
            </div>
            <svg className="chart-svg" viewBox="0 0 1000 280" preserveAspectRatio="none" role="img" aria-label="Traffic and cost chart">
              <path d="M0,235 L100,210 L200,245 L300,78 L400,98 L500,108 L600,92 L700,103 L800,97 L900,110 L1000,102" className="traffic-line" />
              <path d="M0,260 L100,252 L200,264 L300,198 L400,200 L500,198 L600,200 L700,199 L800,198 L900,202 L1000,200" className="cost-line" />
              <line x1="300" y1="20" x2="300" y2="265" className="policy-line" />
              <text x="310" y="36" className="policy-label">Policy Applied</text>
            </svg>
          </section>

          <section className="card policy-card">
            <div className="card-head">
              <h3>HPA Policy Dashboard</h3>
              <p>Current scaling thresholds by workload</p>
            </div>
            <div className="table-wrap">
              <table>
                <thead>
                  <tr>
                    <th>Workload</th>
                    <th>Target</th>
                    <th>Min</th>
                    <th>Max</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  {policyRows.map((row) => (
                    <tr key={row.service}>
                      <td>{row.service}</td>
                      <td>{row.target}</td>
                      <td>{row.min}</td>
                      <td>{row.max}</td>
                      <td>
                        <span className={`badge ${row.status.toLowerCase()}`}>{row.status}</span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>
        </main>
      </div>
    </div>
  );
}

export default Dashboard;