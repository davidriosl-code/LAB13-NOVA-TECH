const TOKEN_KEY = "nova_tech_access"
export const SESSION_EXPIRED = "nova-tech-session-expired"

export const getToken = () => sessionStorage.getItem(TOKEN_KEY)
export const clearToken = () => sessionStorage.removeItem(TOKEN_KEY)

export async function validarSesion(token: string, signal?: AbortSignal): Promise<{ usuario: string; mensaje: string }> {
  const r = await fetch("/api/privado", { signal, headers: { Authorization: `Bearer ${token}` } })
  if (!r.ok) throw new Error(String(r.status))
  return r.json()
}

export async function iniciarSesion(username: string, password: string): Promise<string> {
  const r = await fetch("/api/token/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  })
  if (!r.ok) throw new Error(r.status === 401 ? "Usuario o contraseña incorrectos." : "No se pudo conectar al servicio de autenticación.")
  const data: { access: string; refresh: string } = await r.json()
  const sesion = await validarSesion(data.access)
  // El refresh se demuestra en Postman. La tienda solo conserva access en esta pestaña.
  sessionStorage.setItem(TOKEN_KEY, data.access)
  return sesion.usuario
}
