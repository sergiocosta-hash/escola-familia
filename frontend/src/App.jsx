import { useEffect, useState } from 'react'
import { api } from './api.js'
import ListaAlunos from './componentes/ListaAlunos.jsx'
import SeletorTurma from './componentes/SeletorTurma.jsx'

function App() {
  const [turmas, setTurmas] = useState(null)
  const [erro, setErro] = useState(null)
  const [turmaId, setTurmaId] = useState('')

  useEffect(() => {
    api('/turmas')
      .then((dados) => setTurmas(dados))
      .catch((falha) => setErro(falha.message))
  }, [])

  return (
    <main>
      <h1>Sistema Escola-Família</h1>
      {erro && <p role="alert">{erro}</p>}
      {!erro && !turmas && <p>Carregando…</p>}
      {turmas && <SeletorTurma turmas={turmas} turmaId={turmaId} aoEscolher={setTurmaId} />}
      {turmaId && <ListaAlunos key={turmaId} turmaId={turmaId} />}
    </main>
  )
}

export default App