import './RiskScorecard.css'

function RiskScorecard({ riskLevel, riskScore, locationName }) {
  const getRiskClass = (level) => {
    if (!level) return ''
    const normalized = level.toLowerCase().replace(' ', '-')
    return `risk-${normalized}`
  }

  const scorePercentage = (riskScore / 10) * 100

  return (
    <div className="risk-scorecard">
      <h2>Risk Assessment</h2>
      {locationName && <p className="location">{locationName}</p>}
      <div className={`risk-level ${getRiskClass(riskLevel)}`}>
        {riskLevel}
      </div>
      <div className="risk-score">
        <div className="score-bar">
          <div
            className="score-fill"
            style={{ width: `${scorePercentage}%` }}
          />
        </div>
        <span className="score-text">{riskScore}/10</span>
      </div>
    </div>
  )
}

export default RiskScorecard
