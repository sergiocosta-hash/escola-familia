import { useEffect, useState } from 'react'
import { api } from '../api.js'

function ListaAlunos({ turmaId }) {
  const [alunos, setAlunos] = useState(null)
  const [erro, setErro] = useState(null)

  useEffect(() => {
    api(`/turmas/${turmaId}/alunos`)
      .then((dados) => setAlunos(dados))
      .catch((falha) => setErro(falha.message))
  }, [turmaId])

  if (erro) return <p role="alert">{erro}</p>
  if (!alunos) return <p>Carregando…</p>
  if (alunos.length === 0) return <p>Nenhum aluno nesta turma.</p>

  return (
    <ul>
      {alunos.map((aluno) => (
        <li key={aluno.id}>{aluno.nome}</li>
      ))}
    </ul>
  )
}

export default ListaAlunos