import React, { useState } from 'react';

const AnemiaChecker = () => {
  const [formData, setFormData] = useState({
    hemoglobin: '', age: '', gender: '0', fatigue: '0', is_vegetarian: '0'
  });
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    const response = await fetch('http://localhost:5000/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(formData)
    });
    const data = await response.json();
    setResult(data);
  };

  return (
    <div style={{ padding: '20px', maxWidth: '400px', margin: 'auto', fontFamily: 'sans-serif' }}>
      <h2>Hemoscan AI</h2>
      <form onSubmit={handleSubmit}>
        <input type="number" placeholder="Hemoglobin (g/dL)" step="0.1" 
          onChange={(e) => setFormData({...formData, hemoglobin: e.target.value})} required /><br/><br/>
        
        <input type="number" placeholder="Age" 
          onChange={(e) => setFormData({...formData, age: e.target.value})} required /><br/><br/>

        <select onChange={(e) => setFormData({...formData, gender: e.target.value})}>
          <option value="0">Male</option>
          <option value="1">Female</option>
        </select><br/><br/>

        <label>
          <input type="checkbox" onChange={(e) => setFormData({...formData, fatigue: e.target.checked ? '1' : '0'})} />
          Frequent Fatigue?
        </label><br/><br/>

        <button type="submit" style={{ width: '100%', padding: '10px', background: 'red', color: 'white', border: 'none' }}>
          Analyze Risk
        </button>
      </form>

      {result && (
        <div style={{ marginTop: '20px', borderTop: '1px solid #ccc' }}>
          <h3>Risk Level: {result.risk_level}</h3>
          <p>Risk Probability: {result.probability}%</p>
          <p><strong>Recommendation:</strong> {result.recommendation}</p>
        </div>
      )}
    </div>
  );
};

export default AnemiaChecker;
