import type { Categoria, Producto } from "@/types/catalogo"
import { getToken, SESSION_EXPIRED } from "@/services/auth"

async function solicitar<T>(ruta: string, signal?: AbortSignal): Promise<T> {
  const token = getToken()
  const respuesta = await fetch(`/api/${ruta}`, { signal, headers: token ? { Authorization: `Bearer ${token}` } : {} })
  if (respuesta.status === 401 && !signal?.aborted && token === getToken()) window.dispatchEvent(new Event(SESSION_EXPIRED))
  if (!respuesta.ok) {
    throw new Error(`El servidor respondió con el código ${respuesta.status}`)
  }
  return respuesta.json() as Promise<T>
}

export const obtenerCategorias = (signal?: AbortSignal) =>
  solicitar<Categoria[]>("categorias/", signal)

export const obtenerProductos = (signal?: AbortSignal) =>
  solicitar<Producto[]>("productos/", signal)

export const obtenerRecomendaciones = (categoria: number | null, signal?: AbortSignal) =>
  solicitar<Producto[]>(categoria === null ? "recomendaciones/" : `recomendaciones/?categoria=${categoria}`, signal)
