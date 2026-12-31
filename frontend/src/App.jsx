import { useState } from 'react'
import LinhaDoTempo from './componentes/LinhaDoTempo.jsx'
import ListaAlunos from './componentes/ListaAlunos.jsx'
import SeletorTurma from './componentes/SeletorTurma.jsx'
import { useApi } from './useApi.js'

function App() {
  const { dados: turmas, erro } = useApi('/turmas')
  const [turmaId, setTurmaId] = useState('')
  const [aluno, setAluno] = useState(null)

  function escolherTurma(id) {
    setTurmaId(id)
    setAluno(null)
  }

  return (
    <main>
      <h1>Sistema Escola-Família</h1>
      {erro && <p role="alert">{erro}</p>}
      {!erro && !turmas && <p>Carregando…</p>}
      {turmas && <SeletorTurma turmas={turmas} turmaId={turmaId} aoEscolher={escolherTurma} />}
      {turmaId && <ListaAlunos key={`turma-${turmaId}`} turmaId={turmaId} aoEscolher={setAluno} />}
      {aluno && <LinhaDoTempo key={`aluno-${aluno.id}`} aluno={aluno} />}
    </main>
  )
}

export default App