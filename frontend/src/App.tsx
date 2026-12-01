import { useEffect, useState } from "react"
import { CatalogoPage } from "@/pages/CatalogoPage"
import { LoginPage } from "@/pages/LoginPage"
import { getToken, clearToken, validarSesion, SESSION_EXPIRED } from "@/services/auth"

export default function App() {
  const [usuario, setUsuario] = useState<string | null>(null)
  const [estado, setEstado] = useState<"checking" | "ready" | "error">("checking")
  const [aviso, setAviso] = useState("")
  const [reintento, setReintento] = useState(0)

  useEffect(() => {
    const controller = new AbortController()
    const token = getToken()
    if (!token) {
      setEstado("ready")
    } else {
      validarSesion(token, controller.signal)
        .then(data => { if (!controller.signal.aborted) { setUsuario(data.usuario); setEstado("ready") } })
        .catch(err => {
          if (controller.signal.aborted) return
          if (err instanceof Error && err.message === "401") {
            clearToken()
            setUsuario(null)
            setAviso("Tu sesión no es válida o ha expirado. Inicia sesión nuevamente.")
            setEstado("ready")
          } else setEstado("error")
        })
    }
    return () => controller.abort()
  }, [reintento])

  useEffect(() => {
    function expirar() {
      clearToken()
      setUsuario(null)
      setEstado("ready")
      setAviso("Tu sesión ha expirado. Inicia sesión nuevamente.")
    }
    window.addEventListener(SESSION_EXPIRED, expirar)
    return () => window.removeEventListener(SESSION_EXPIRED, expirar)
  }, [])

  useEffect(() => {
    if (!usuario) return
    const interval = window.setInterval(() => {
      const token = getToken()
      try {
        if (!token) throw new Error("Sin token")
        const payload = JSON.parse(atob(token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/")))
        if (payload.exp * 1000 <= Date.now()) throw new Error("Expirado")
      } catch { window.dispatchEvent(new Event(SESSION_EXPIRED)) }
    }, 1000)
    return () => window.clearInterval(interval)
  }, [usuario])

  function salir() {
    clearToken()
    setUsuario(null)
    setAviso("Sesión cerrada correctamente. Token eliminado.")
    setEstado("ready")
    window.history.replaceState(null, "", window.location.pathname)
    window.scrollTo(0, 0)
  }

  if (estado === "checking") return <main className="grid min-h-screen place-items-center bg-zinc-950 text-white" role="status">Verificando sesión segura...</main>
  if (estado === "error") return <main className="grid min-h-screen place-items-center bg-zinc-950 p-6 text-white"><div role="alert" className="text-center"><p>No se pudo verificar la sesión con Django.</p><button className="m-3 rounded-xl bg-violet-600 px-5 py-3" onClick={() => { setEstado("checking"); setReintento(n => n+1) }}>Reintentar</button><button className="underline" onClick={salir}>Cerrar sesión</button></div></main>
  if (!usuario) return <LoginPage aviso={aviso} onLogin={nombre => { setUsuario(nombre); setAviso(""); setEstado("ready"); window.scrollTo(0, 0) }} />
  return <>
    <div className="flex flex-wrap items-center justify-between gap-3 bg-violet-950 px-5 py-3 text-sm text-white">
      <span className="flex items-center gap-2"><span className="size-2 rounded-full bg-emerald-400"/> Sesión autenticada · {usuario}</span>
      <button onClick={salir} className="rounded-full border border-white/30 px-4 py-2 font-semibold hover:bg-white/10">Cerrar sesión</button>
    </div>
    <CatalogoPage />
  </>
}
