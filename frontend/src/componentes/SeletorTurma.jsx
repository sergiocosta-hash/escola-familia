function SeletorTurma({ turmas, turmaId, aoEscolher }) {
  return (
    <label>
      Turma{' '}
      <select value={turmaId} onChange={(evento) => aoEscolher(evento.target.value)}>
        <option value="">Escolha uma turma</option>
        {turmas.map((turma) => (
          <option key={turma.id} value={turma.id}>
            {turma.nome}
          </option>
        ))}
      </select>
    </label>
  )
}

export default SeletorTurma