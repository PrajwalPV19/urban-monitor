import UploadWidget from './components/UploadWidget';
import LiveFeed from './components/LiveFeed';
import { ShieldCheck } from 'lucide-react';

function App() {
  return (
    <div className="app-container">
      <header className="header animate-enter">
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <ShieldCheck size={36} color="var(--accent-cyan)" />
          <h1>Urban Infrastructure Monitor</h1>
        </div>
      </header>

      <main className="dashboard-grid">
        <section className="left-panel">
          <UploadWidget />
        </section>
        
        <section className="right-panel">
          <LiveFeed />
        </section>
      </main>
    </div>
  );
}

export default App;
