import { useEffect, useState } from 'react'
import { api } from './api.js'

export function useApi(caminho) {
  const [dados, setDados] = useState(null)
  const [erro, setErro] = useState(null)

  useEffect(() => {
    let ativo = true
    api(caminho)
      .then((resposta) => {
        if (ativo) setDados(resposta)
      })
      .catch((falha) => {
        if (ativo) setErro(falha.message)
      })
    return () => {
      ativo = false
    }
  }, [caminho])

  return { dados, erro }
}