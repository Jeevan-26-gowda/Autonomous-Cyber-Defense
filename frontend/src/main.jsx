import React, { useEffect, useMemo, useState } from 'react';
import { createRoot } from 'react-dom/client';
import {
  Activity,
  AlertTriangle,
  Bot,
  CheckCircle2,
  Lock,
  Radar,
  Shield,
  ShieldAlert,
  Zap,
} from 'lucide-react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Tooltip,
  Legend,
} from 'chart.js';
import { Line, Bar } from 'react-chartjs-2';
import './styles.css';

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, BarElement, Tooltip, Legend);

const API_BASE = 'http://127.0.0.1:8000/api';

function App() {
  const [events, setEvents] = useState([]);
  const [latest, setLatest] = useState(null);
  const [verification, setVerification] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  async function fetchEvents() {
    const response = await fetch(`${API_BASE}/events?limit=25`);
    if (!response.ok) throw new Error('Unable to fetch events');
    const data = await response.json();
    setEvents(data);
    if (data.length > 0) setLatest(data[0]);
  }

  async function verifyLogs() {
    const response = await fetch(`${API_BASE}/logs/verify`);
    if (!response.ok) throw new Error('Unable to verify logs');
    setVerification(await response.json());
  }

  async function simulate(kind) {
    setLoading(true);
    setError('');
    try {
      const response = await fetch(`${API_BASE}/simulate/${kind}`, { method: 'POST' });
      if (!response.ok) {
        const body = await response.json();
        throw new Error(body.detail || 'Simulation failed');
      }
      const event = await response.json();
      setLatest(event);
      await fetchEvents();
      await verifyLogs();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchEvents().catch(() => setEvents([]));
    verifyLogs().catch(() => setVerification(null));
  }, []);

  const riskChart = useMemo(() => {
    const ordered = [...events].reverse();
    return {
      labels: ordered.map((event) => event.detection.attack_type),
      datasets: [
        {
          label: 'Risk Score',
          data: ordered.map((event) => event.decision.risk_score),
          borderColor: '#e11d48',
          backgroundColor: 'rgba(225, 29, 72, 0.16)',
          tension: 0.35,
          fill: true,
        },
      ],
    };
  }, [events]);

  const attackBreakdown = useMemo(() => {
    const counts = events.reduce((acc, event) => {
      const key = event.detection.attack_type;
      acc[key] = (acc[key] || 0) + 1;
      return acc;
    }, {});

    return {
      labels: Object.keys(counts),
      datasets: [
        {
          label: 'Events',
          data: Object.values(counts),
          backgroundColor: ['#2563eb', '#dc2626', '#f59e0b', '#7c3aed', '#059669'],
        },
      ],
    };
  }, [events]);

  return (
    <main className="app-shell">
      <header className="topbar">
        <div>
          <p className="eyebrow">Final Year Project</p>
          <h1>Autonomous Cyber Defense System</h1>
        </div>
        <div className="status-pill">
          <Shield size={18} />
          Self-Healing Simulation
        </div>
      </header>

      <section className="simulation-band">
        <button onClick={() => simulate('normal')} disabled={loading}>
          <CheckCircle2 size={18} /> Normal
        </button>
        <button onClick={() => simulate('ddos')} disabled={loading}>
          <Zap size={18} /> Simulate DDoS
        </button>
        <button onClick={() => simulate('brute_force')} disabled={loading}>
          <Lock size={18} /> Brute Force
        </button>
        <button onClick={() => simulate('malware')} disabled={loading}>
          <ShieldAlert size={18} /> Malware
        </button>
        <button onClick={() => simulate('anomaly')} disabled={loading}>
          <Radar size={18} /> Anomaly
        </button>
      </section>

      {error && <div className="error-banner">{error}</div>}

      <section className="dashboard-grid">
        <Panel title="Live Decision" icon={<Bot size={20} />}>
          {latest ? <DecisionView event={latest} /> : <EmptyState text="Run a simulation to see the decision engine." />}
        </Panel>

        <Panel title="Tamper-Proof Log" icon={<Shield size={20} />}>
          {verification ? (
            <div className={verification.valid ? 'verify valid' : 'verify invalid'}>
              <strong>{verification.valid ? 'Verified' : 'Tampering Detected'}</strong>
              <span>{verification.message}</span>
              <small>{verification.checked_entries} entries checked</small>
            </div>
          ) : (
            <EmptyState text="No verification result yet." />
          )}
        </Panel>

        <Panel title="Risk Score Trend" icon={<Activity size={20} />} wide>
          {events.length ? <Line data={riskChart} options={chartOptions(100)} /> : <EmptyState text="Risk graph appears after events are created." />}
        </Panel>

        <Panel title="Attack Analytics" icon={<AlertTriangle size={20} />}>
          {events.length ? <Bar data={attackBreakdown} options={chartOptions()} /> : <EmptyState text="Attack counts appear after simulation." />}
        </Panel>

        <Panel title="Event Feed" icon={<Radar size={20} />} wide>
          <EventFeed events={events} />
        </Panel>
      </section>
    </main>
  );
}

function Panel({ title, icon, wide = false, children }) {
  return (
    <article className={wide ? 'panel panel-wide' : 'panel'}>
      <div className="panel-title">
        {icon}
        <h2>{title}</h2>
      </div>
      {children}
    </article>
  );
}

function DecisionView({ event }) {
  const topFactors = event.detection.explanation || [];
  return (
    <div className="decision-view">
      <div className="metric-row">
        <Metric label="Attack" value={event.detection.attack_type} />
        <Metric label="Confidence" value={`${event.detection.confidence}%`} />
        <Metric label="Risk" value={`${event.decision.risk_score}/100`} accent={event.decision.risk_level} />
      </div>
      <div className="action-box">
        <span>{event.decision.response_mode}</span>
        <strong>{event.decision.action}</strong>
        <p>{event.decision.reason}</p>
        <small>{event.response.message}</small>
      </div>
      <div className="xai-list">
        <h3>Explainable AI Factors</h3>
        {topFactors.map((factor) => (
          <div className="factor" key={factor.feature}>
            <span>{factor.feature}</span>
            <strong>{factor.importance}%</strong>
          </div>
        ))}
      </div>
    </div>
  );
}

function Metric({ label, value, accent = '' }) {
  return (
    <div className={`metric ${accent.toLowerCase()}`}>
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  );
}

function EventFeed({ events }) {
  if (!events.length) return <EmptyState text="No events yet." />;

  return (
    <div className="event-feed">
      {events.map((event) => (
        <div className="event-row" key={event.event_id}>
          <div>
            <strong>{event.detection.attack_type}</strong>
            <span>{event.source_ip}</span>
          </div>
          <div>
            <strong>{event.decision.action}</strong>
            <span>{new Date(event.timestamp).toLocaleString()}</span>
          </div>
          <div className={`risk-badge ${event.decision.risk_level.toLowerCase()}`}>
            {event.decision.risk_level}
          </div>
        </div>
      ))}
    </div>
  );
}

function EmptyState({ text }) {
  return <div className="empty-state">{text}</div>;
}

function chartOptions(max) {
  return {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { labels: { color: '#334155' } },
    },
    scales: {
      x: { ticks: { color: '#64748b' }, grid: { color: 'rgba(100, 116, 139, 0.14)' } },
      y: {
        suggestedMax: max,
        ticks: { color: '#64748b' },
        grid: { color: 'rgba(100, 116, 139, 0.14)' },
      },
    },
  };
}

createRoot(document.getElementById('root')).render(<App />);
