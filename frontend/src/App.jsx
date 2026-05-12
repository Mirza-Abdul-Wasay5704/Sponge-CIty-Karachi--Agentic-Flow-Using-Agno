import { useState } from 'react'
import axios from 'axios'
import RiskScorecard from './components/RiskScorecard'
import ContextPanel from './components/ContextPanel'
import Interventions from './components/Interventions'
import ToolCallResults from './components/ToolCallResults'
import './App.css'

function App() {
  const [riskData, setRiskData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [latitude, setLatitude] = useState('')
  const [longitude, setLongitude] = useState('')

  const handleAnalyze = async () => {
    if (!latitude || !longitude) {
      setError('Please enter both latitude and longitude')
      return
    }

    setLoading(true)
    setError(null)
    setRiskData(null)

    try {
      // Use /api/audit which will be proxied to http://localhost:8000/audit in dev
      const response = await axios.post('/api/audit', {
        latitude: parseFloat(latitude),
        longitude: parseFloat(longitude),
      })
      setRiskData(response.data)
    } catch (err) {
      console.error('Error fetching risk analysis:', err)
      const errorMessage =
        err.response?.data?.detail ||
        err.message ||
        'Failed to analyze risk. Please check the backend connection.'
      setError(errorMessage)
    } finally {
      setLoading(false)
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleAnalyze()
    }
  }

  return (
    <div className="App">
      <header className="app-header">
        <h1>🌍 Sponge City Urban Risk Auditor</h1>
        <p className="subtitle">Flood Risk Assessment for Urban Areas</p>
      </header>

      <div className="input-section">
        <input
          type="number"
          placeholder="Latitude"
          value={latitude}
          onChange={(e) => setLatitude(e.target.value)}
          onKeyPress={handleKeyPress}
          disabled={loading}
          step="0.0001"
        />
        <input
          type="number"
          placeholder="Longitude"
          value={longitude}
          onChange={(e) => setLongitude(e.target.value)}
          onKeyPress={handleKeyPress}
          disabled={loading}
          step="0.0001"
        />
        <button onClick={handleAnalyze} disabled={loading} className="analyze-btn">
          {loading ? '🔄 Analyzing...' : '🔍 Analyze Risk'}
        </button>
      </div>

      {error && (
        <div className="error-message">
          <span className="error-icon">⚠️</span>
          <div>
            <strong>Error:</strong> {error}
          </div>
        </div>
      )}

      {riskData && (
        <div className="results">
          <RiskScorecard
            riskLevel={riskData.risk_level}
            riskScore={riskData.risk_score}
            locationName={riskData.location_name}
          />

          <ToolCallResults
            rawData={riskData.raw_data}
            newsContext={riskData.news_context}
          />

          <ContextPanel reasoning={riskData.reasoning} />

          <Interventions suggestedInterventions={riskData.suggested_interventions} />
        </div>
      )}

      {!riskData && !error && !loading && (
        <div className="welcome-message">
          <p>Enter coordinates above to assess flood risk for a location.</p>
          <p className="example-hint">Example: Karachi (24.8333°N, 67.1333°E)</p>
        </div>
      )}
    </div>
  )
}

export default App
