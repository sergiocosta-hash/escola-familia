export async function api(caminho) {
  const resposta = await fetch(`/api${caminho}`)
  if (!resposta.ok) {
    throw new Error('Não foi possível carregar os dados.')
  }
  return resposta.json()
}