import { useState } from 'react';
import { UploadCloud, CheckCircle, Loader2 } from 'lucide-react';
import './UploadWidget.css';

export default function UploadWidget({ onUploadSuccess }) {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState('idle'); // idle, uploading, success, error
  
  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setStatus('idle');
    }
  };

  const handleUpload = async () => {
    if (!file) return;
    setStatus('uploading');
    
    const formData = new FormData();
    formData.append('file', file);

    try {
      const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/api/v1/upload`, {
        method: 'POST',
        body: formData,
      });
      
      if (!response.ok) throw new Error('Upload failed');
      
      setStatus('success');
      setTimeout(() => {
        setFile(null);
        setStatus('idle');
      }, 3000);
      
      if (onUploadSuccess) onUploadSuccess();
    } catch (err) {
      console.error(err);
      setStatus('error');
    }
  };

  return (
    <div className="glass-panel upload-widget animate-enter" style={{ animationDelay: '0.1s' }}>
      <h2 className="widget-title">Simulate Camera Feed</h2>
      <p className="widget-subtitle">Upload an image of an infrastructure issue to trigger the AI analysis pipeline.</p>
      
      <div className="upload-area">
        <input 
          type="file" 
          id="file-upload" 
          className="file-input" 
          accept="image/*"
          onChange={handleFileChange}
        />
        <label htmlFor="file-upload" className="file-label">
          <UploadCloud className="upload-icon" size={48} />
          <span>{file ? file.name : 'Click or Drag image here'}</span>
        </label>
      </div>
      
      <div className="action-area">
        <button 
          className="btn-primary" 
          onClick={handleUpload} 
          disabled={!file || status === 'uploading'}
        >
          {status === 'uploading' ? (
            <><Loader2 className="spin-icon" size={18} /> Processing...</>
          ) : status === 'success' ? (
            <><CheckCircle size={18} /> Uploaded</>
          ) : 'Analyze Image'}
        </button>
        {status === 'error' && <span className="error-text">Upload failed. Is backend running?</span>}
      </div>
    </div>
  );
}
