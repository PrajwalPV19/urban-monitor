import { useState, useEffect } from 'react';
import { Activity } from 'lucide-react';
import IssueCard from './IssueCard';
import './LiveFeed.css';

export default function LiveFeed() {
  const [issues, setIssues] = useState([]);
  const [isConnected, setIsConnected] = useState(false);

  useEffect(() => {
    // Connect to FastAPI WebSocket
    const wsUrl = import.meta.env.VITE_WS_URL || 'ws://localhost:8000';
    const ws = new WebSocket(`${wsUrl}/ws/issues`);

    ws.onopen = () => {
      console.log('WebSocket connected');
      setIsConnected(true);
    };

    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (data.event === 'processing_complete') {
          // Add new issue to top of the list
          setIssues(prev => [data, ...prev]);
        }
      } catch (err) {
        console.error('Failed to parse WebSocket message:', err);
      }
    };

    ws.onclose = () => {
      console.log('WebSocket disconnected');
      setIsConnected(false);
    };

    return () => {
      ws.close();
    };
  }, []);

  return (
    <div className="live-feed-container animate-enter" style={{ animationDelay: '0.2s' }}>
      <div className="feed-header">
        <h2 className="widget-title">Live Issue Feed</h2>
        <div className="status-indicator">
          <span className="status-dot" style={{ 
            backgroundColor: isConnected ? 'var(--severity-low)' : 'var(--severity-high)',
            animation: isConnected ? 'pulseGlow 2s infinite' : 'none',
            boxShadow: isConnected ? 'none' : '0 0 0 4px rgba(239, 68, 68, 0.2)'
          }}></span>
          {isConnected ? 'System Live' : 'Offline'}
        </div>
      </div>
      
      {issues.length === 0 ? (
        <div className="empty-state">
          <Activity size={48} className="empty-icon" />
          <p>No issues detected yet.</p>
          <p className="empty-subtitle">Upload an image to simulate a camera detection.</p>
        </div>
      ) : (
        <div className="issues-list">
          {issues.map((issue, idx) => (
            <IssueCard key={`${issue.filename}-${idx}`} issue={issue} />
          ))}
        </div>
      )}
    </div>
  );
}
