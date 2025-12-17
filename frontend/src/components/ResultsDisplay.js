import React from 'react';
import './ResultsDisplay.css';

function ResultsDisplay({ result, onNewSearch }) {
  const { disclaimer, analysis, timestamp } = result;

  const getPriorityColor = (priority) => {
    switch (priority?.toLowerCase()) {
      case 'urgent':
        return '#dc3545';
      case 'high':
        return '#ff9800';
      case 'medium':
        return '#ffc107';
      case 'low':
        return '#28a745';
      default:
        return '#666';
    }
  };

  const getConfidenceColor = (confidence) => {
    switch (confidence?.toLowerCase()) {
      case 'high':
        return '#28a745';
      case 'medium':
        return '#ffc107';
      case 'low':
        return '#ff9800';
      default:
        return '#666';
    }
  };

  return (
    <div className="results-container">
      <div className="disclaimer-box">
        <strong>⚠️ Medical Disclaimer:</strong>
        <p>
          {disclaimer || 'This tool is for EDUCATIONAL PURPOSES ONLY and does not constitute medical advice. '
          + 'It should not be used for diagnosing medical conditions or replacing professional medical advice. '
          + 'Always consult a qualified healthcare provider for proper diagnosis and treatment.'}
        </p>
      </div>

      {analysis?.probable_conditions && analysis.probable_conditions.length > 0 && (
        <section className="results-section">
          <h2>Probable Conditions</h2>
          <div className="conditions-list">
            {analysis.probable_conditions.map((condition, index) => (
              <div key={index} className="condition-card">
                <div className="condition-header">
                  <h3>{condition.condition}</h3>
                  {condition.confidence && (
                    <span 
                      className="confidence-badge"
                      style={{ backgroundColor: getConfidenceColor(condition.confidence) }}
                    >
                      {condition.confidence}
                    </span>
                  )}
                </div>
                {condition.description && (
                  <p className="condition-description">{condition.description}</p>
                )}
                {condition.symptoms_match && (
                  <div className="symptoms-match">
                    <strong>Symptom Match:</strong>
                    <p>{condition.symptoms_match}</p>
                  </div>
                )}
              </div>
            ))}
          </div>
        </section>
      )}

      {analysis?.recommendations && analysis.recommendations.length > 0 && (
        <section className="results-section">
          <h2>Recommended Next Steps</h2>
          <div className="recommendations-list">
            {analysis.recommendations.map((rec, index) => (
              <div key={index} className="recommendation-card">
                <div className="recommendation-header">
                  {rec.priority && (
                    <span 
                      className="priority-badge"
                      style={{ backgroundColor: getPriorityColor(rec.priority) }}
                    >
                      {rec.priority}
                    </span>
                  )}
                  <strong>{rec.action}</strong>
                </div>
                {rec.reason && (
                  <p className="recommendation-reason">{rec.reason}</p>
                )}
              </div>
            ))}
          </div>
        </section>
      )}

      {analysis?.important_notes && (
        <section className="results-section">
          <h2>Important Notes</h2>
          <div className="notes-box">
            {analysis.important_notes}
          </div>
        </section>
      )}

      <div className="results-footer">
        <small className="timestamp">
          Analysis performed: {new Date(timestamp).toLocaleString()}
        </small>
        <button className="new-search-btn" onClick={onNewSearch}>
          ← New Search
        </button>
      </div>
    </div>
  );
}

export default ResultsDisplay;
