import './ToolCallResults.css'

function ToolCallResults({ rawData, newsContext }) {
  return (
    <div className="tool-call-results">
      <h2>Tool Call Results</h2>

      {/* Environmental Data */}
      <div className="tool-section">
        <h3>📍 Environmental Data</h3>
        <div className="data-grid">
          <div className="data-item">
            <label>Location:</label>
            <span>{rawData?.location_name || 'N/A'}</span>
          </div>
          <div className="data-item">
            <label>Latitude:</label>
            <span>{rawData?.latitude?.toFixed(4) || 'N/A'}</span>
          </div>
          <div className="data-item">
            <label>Longitude:</label>
            <span>{rawData?.longitude?.toFixed(4) || 'N/A'}</span>
          </div>
          <div className="data-item">
            <label>Elevation:</label>
            <span>{rawData?.elevation_m?.toFixed(2)} m</span>
          </div>
          <div className="data-item">
            <label>Low Elevation Risk:</label>
            <span className={rawData?.low_elevation_flag ? 'flag-high' : 'flag-low'}>
              {rawData?.low_elevation_flag ? '⚠️ Yes (< 10m)' : '✓ No (≥ 10m)'}
            </span>
          </div>
        </div>
      </div>

      {/* News Search Results */}
      <div className="tool-section">
        <h3>🔍 News Search Results</h3>
        
        {newsContext?.recent_incidents && newsContext.recent_incidents.length > 0 ? (
          <div className="subsection">
            <h4>Recent Incidents</h4>
            <ul className="incidents-list">
              {newsContext.recent_incidents.map((incident, idx) => (
                <li key={idx}>{incident}</li>
              ))}
            </ul>
          </div>
        ) : (
          <div className="subsection">
            <h4>Recent Incidents</h4>
            <p className="no-data">No recent incidents found</p>
          </div>
        )}

        {newsContext?.infrastructure_notes && newsContext.infrastructure_notes.length > 0 ? (
          <div className="subsection">
            <h4>Infrastructure Notes</h4>
            <ul className="infrastructure-list">
              {newsContext.infrastructure_notes.map((note, idx) => (
                <li key={idx}>{note}</li>
              ))}
            </ul>
          </div>
        ) : (
          <div className="subsection">
            <h4>Infrastructure Notes</h4>
            <p className="no-data">No infrastructure notes found</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default ToolCallResults
