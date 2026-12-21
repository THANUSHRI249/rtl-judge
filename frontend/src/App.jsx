import { useEffect, useState } from 'react'

function App() {
  const [problems, setProblems] = useState([])
  const [error, setError] = useState('')

  useEffect(() => {
    fetch('/api/problems')
      .then((res) => res.json())
      .then((data) => setProblems(data))
      .catch(() => setError('Backend not reachable'))
  }, [])

  return (
    <div style={{ maxWidth: 800, margin: '0 auto', padding: 24, textAlign: 'left' }}>
      <h1>RTL Judge</h1>
      <p>Practice Verilog problems.</p>

      {error && <p>{error}</p>}

      {problems.map((p) => (
        <div
          key={p.id}
          style={{
            border: '1px solid #ccc',
            borderRadius: 8,
            padding: 16,
            marginBottom: 12,
          }}
        >
          <h3>
            {p.id}. {p.title}
          </h3>
          <strong>{p.difficulty}</strong>
          <p>{p.description}</p>
        </div>
      ))}
    </div>
  )
}

export default App