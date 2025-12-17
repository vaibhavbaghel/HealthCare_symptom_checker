import React, { useState } from 'react';
import './SymptomForm.css';

function SymptomForm({ onSubmit, loading }) {
  const [formData, setFormData] = useState({
    symptoms: '',
    age: '',
    gender: '',
    duration: ''
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!formData.symptoms.trim()) {
      alert('Please enter at least one symptom');
      return;
    }
    
    // Prepare data for submission
    const submitData = {
      symptoms: formData.symptoms,
      ...(formData.age && { age: parseInt(formData.age) }),
      ...(formData.gender && { gender: formData.gender }),
      ...(formData.duration && { duration: formData.duration })
    };
    
    onSubmit(submitData);
  };

  return (
    <div className="symptom-form-container">
      <h2>Describe Your Symptoms</h2>
      <p className="form-instruction">
        Please provide details about your symptoms. The more information you provide, 
        the more helpful the analysis will be.
      </p>

      <form onSubmit={handleSubmit} className="symptom-form">
        <div className="form-group full-width">
          <label htmlFor="symptoms">Symptoms *</label>
          <textarea
            id="symptoms"
            name="symptoms"
            value={formData.symptoms}
            onChange={handleChange}
            placeholder="Describe your symptoms in detail (e.g., 'I have a persistent dry cough for 3 days, sore throat, and mild fever')"
            rows={6}
            disabled={loading}
            required
          />
          <small>Be as specific as possible about your symptoms</small>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label htmlFor="age">Age</label>
            <input
              type="number"
              id="age"
              name="age"
              value={formData.age}
              onChange={handleChange}
              placeholder="e.g., 35"
              min="0"
              max="150"
              disabled={loading}
            />
          </div>

          <div className="form-group">
            <label htmlFor="gender">Gender</label>
            <select
              id="gender"
              name="gender"
              value={formData.gender}
              onChange={handleChange}
              disabled={loading}
            >
              <option value="">Select (optional)</option>
              <option value="Male">Male</option>
              <option value="Female">Female</option>
              <option value="Other">Other</option>
              <option value="Prefer not to say">Prefer not to say</option>
            </select>
          </div>
        </div>

        <div className="form-group full-width">
          <label htmlFor="duration">Duration</label>
          <input
            type="text"
            id="duration"
            name="duration"
            value={formData.duration}
            onChange={handleChange}
            placeholder="e.g., 'For the past 3 days' or '1 week'"
            disabled={loading}
          />
        </div>

        <button 
          type="submit" 
          className="submit-btn"
          disabled={loading}
        >
          {loading ? 'Analyzing Symptoms...' : 'Analyze Symptoms'}
        </button>
      </form>

      <div className="form-note">
        <strong>⚠️ Important:</strong> This is an educational tool only. 
        Results should not be used for self-diagnosis. 
        Always consult a healthcare professional for proper medical evaluation.
      </div>
    </div>
  );
}

export default SymptomForm;
