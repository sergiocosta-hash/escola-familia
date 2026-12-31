import { useState } from 'react'
import ListaAlunos from './componentes/ListaAlunos.jsx'
import SeletorTurma from './componentes/SeletorTurma.jsx'
import { useApi } from './useApi.js'

function App() {
  const { dados: turmas, erro } = useApi('/turmas')
  const [turmaId, setTurmaId] = useState('')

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