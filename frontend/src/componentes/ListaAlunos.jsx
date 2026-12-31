import { useApi } from '../useApi.js'

function ListaAlunos({ turmaId }) {
  const { dados: alunos, erro } = useApi(`/turmas/${turmaId}/alunos`)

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