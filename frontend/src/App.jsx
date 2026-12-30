import { useEffect, useState } from 'react'
import { api } from './api.js'

function App() {
  const [turmas, setTurmas] = useState(null)
  const [erro, setErro] = useState(null)

  useEffect(() => {
    api('/turmas')
      .then((dados) => setTurmas(dados))
      .catch((falha) => setErro(falha.message))
  }, [])

  return (
    <main>
      <h1>Sistema Escola-Família</h1>
      <h2>Turmas</h2>
      {erro && <p role="alert">{erro}</p>}
      {!erro && !turmas && <p>Carregando…</p>}
      {turmas && (
        <ul>
          {turmas.map((turma) => (
            <li key={turma.id}>{turma.nome}</li>
          ))}
        </ul>
      )}
    </main>
  )
}

export default App