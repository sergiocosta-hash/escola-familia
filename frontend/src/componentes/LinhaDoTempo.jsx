import { useApi } from '../useApi.js'

function formatarDataHora(texto) {
  return new Date(texto).toLocaleString('pt-BR', { dateStyle: 'short', timeStyle: 'short' })
}

function LinhaDoTempo({ aluno }) {
  const { dados: ocorrencias, erro } = useApi(`/alunos/${aluno.id}/ocorrencias`)

  return (
    <section>
      <h2>{aluno.nome}</h2>
      {erro && <p role="alert">{erro}</p>}
      {!erro && !ocorrencias && <p>Carregando…</p>}
      {ocorrencias?.length === 0 && <p>Nenhuma ocorrência registrada.</p>}
      <ol>
        {ocorrencias?.map((ocorrencia) => (
          <li key={ocorrencia.id}>
            <strong>{ocorrencia.tipo.nome}</strong>
            <p>{ocorrencia.descricao}</p>
            <small>
              {formatarDataHora(ocorrencia.data_hora)} · {ocorrencia.registrado_por}
            </small>
          </li>
        ))}
      </ol>
    </section>
  )
}

export default LinhaDoTempo