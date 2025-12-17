import React, { useState } from 'react';
import axios from 'axios';
import './App.css';
import SymptomForm from './components/SymptomForm';
import ResultsDisplay from './components/ResultsDisplay';

function App() {
  const [activeTab, setActiveTab] = useState('checker');
  const [analysisResult, setAnalysisResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

  const handleAnalyzeSymptoms = async (formData) => {
    setLoading(true);
    setError(null);
    
    try {
      const response = await axios.post(`${API_URL}/api/analyze-symptoms`, formData);
      setAnalysisResult(response.data);
      setActiveTab('results');
    } catch (err) {
      setError(
        err.response?.data?.error || 
        'Failed to analyze symptoms. Please try again.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="app-header">
        <h1>🏥 Healthcare Symptom Checker</h1>
        <p className="disclaimer-header">Educational Tool - Not Medical Advice</p>
      </header>

      <nav className="nav-tabs">
        <button 
          className={`tab ${activeTab === 'checker' ? 'active' : ''}`}
          onClick={() => setActiveTab('checker')}
        >
          Symptom Checker
        </button>
      </nav>

      <main className="main-content">
        {error && (
          <div className="error-banner">
            <strong>Error:</strong> {error}
          </div>
        )}

        {activeTab === 'checker' && (
          <div className="tab-content">
            <SymptomForm 
              onSubmit={handleAnalyzeSymptoms}
              loading={loading}
            />
          </div>
        )}

        {activeTab === 'results' && analysisResult && (
          <div className="tab-content">
            <ResultsDisplay 
              result={analysisResult}
              onNewSearch={() => {
                setActiveTab('checker');
                setAnalysisResult(null);
              }}
            />
          </div>
        )}
      </main>

      <footer className="app-footer">
        <p>
          <strong>Medical Disclaimer:</strong> This tool is for educational purposes only. 
          It does not replace professional medical advice. Always consult a qualified healthcare provider.
        </p>
      </footer>
    </div>
  );
}

export default App;
