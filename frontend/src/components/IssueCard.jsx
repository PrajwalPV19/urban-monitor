import { AlertTriangle, MapPin, Map, ArrowRight } from 'lucide-react';
import './IssueCard.css';

export default function IssueCard({ issue }) {
  // Determine severity color
  const severityColor = 
    issue.agent?.priority?.toLowerCase() === 'high' ? 'var(--severity-high)' :
    issue.agent?.priority?.toLowerCase() === 'medium' ? 'var(--severity-medium)' :
    'var(--severity-low)';

  // Format detections
  const detections = issue.vision?.length > 0 
    ? issue.vision.map(d => `${d.class} (${(d.confidence * 100).toFixed(0)}%)`).join(', ') 
    : 'Unknown issue';

  return (
    <div className="glass-panel issue-card animate-enter">
      <div className="issue-header">
        <div className="issue-title-area">
          <AlertTriangle color={severityColor} size={24} />
          <h3 className="issue-title">{detections}</h3>
        </div>
        <span className="severity-badge" style={{ borderColor: severityColor, color: severityColor }}>
          {issue.agent?.priority || 'Pending'} Priority
        </span>
      </div>

      <div className="issue-body">
        {issue.filename && (
          <div className="issue-image-placeholder">
            Processed: {issue.filename}
          </div>
        )}
        
        <div className="issue-details">
          <div className="detail-row">
            <Map size={16} className="detail-icon" />
            <span className="detail-label">Routing:</span>
            <span className="detail-value">{issue.agent?.routing || 'Unassigned'}</span>
          </div>
          
          <div className="detail-row">
            <MapPin size={16} className="detail-icon" />
            <span className="detail-label">Action:</span>
            <span className="detail-value">{issue.agent?.recommended_action || 'Review needed'}</span>
          </div>
        </div>
      </div>
      
      <div className="issue-footer">
        <button className="btn-secondary">
          View Details <ArrowRight size={16} />
        </button>
      </div>
    </div>
  );
}
