import './Interventions.css'

function Interventions({ suggestedInterventions }) {
  return (
    <div className="interventions">
      <h2>🏗️ Recommended Sponge City Interventions</h2>
      {suggestedInterventions && suggestedInterventions.length > 0 ? (
        <ul className="interventions-list">
          {suggestedInterventions.map((intervention, index) => (
            <li key={index}>{intervention}</li>
          ))}
        </ul>
      ) : (
        <p>No interventions recommended</p>
      )}
    </div>
  )
}

export default Interventions
