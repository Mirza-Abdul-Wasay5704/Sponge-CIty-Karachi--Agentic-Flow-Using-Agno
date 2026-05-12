import './ContextPanel.css'

function ContextPanel({ reasoning }) {
  return (
    <div className="context-panel">
      <h2>Risk Analysis Reasoning</h2>
      {reasoning ? (
        <div className="reasoning-text">
          <p>{reasoning}</p>
        </div>
      ) : (
        <p>No reasoning available</p>
      )}
    </div>
  )
}

export default ContextPanel
