import { useState } from "react"
import type { FormEvent } from "react"
import { iniciarSesion } from "@/services/auth"

export function LoginPage({ aviso, onLogin }: { aviso: string; onLogin: (nombre: string) => void }) {
  const [usuario, setUsuario] = useState("")
  const [password, setPassword] = useState("")
  const [mostrar, setMostrar] = useState(false)
  const [error, setError] = useState("")
  const [cargando, setCargando] = useState(false)

  async function ingresar(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    setError("")
    setCargando(true)
    try { onLogin(await iniciarSesion(usuario.trim(), password)) }
    catch (err) { setError(err instanceof Error ? err.message : "No se pudo iniciar sesión.") }
    finally { setCargando(false) }
  }

  return <main className="grid min-h-screen bg-[#101017] text-white lg:grid-cols-2">
    <section className="relative hidden overflow-hidden border-r border-white/10 p-12 lg:flex lg:flex-col lg:justify-center xl:p-20">
      <div className="pointer-events-none absolute -right-32 -top-32 size-[500px] rounded-full bg-violet-600/30 blur-[100px]" />
      <div className="relative">
        <p className="text-sm font-bold tracking-widest text-violet-300">NOVA.TECH / ACCESO SEGURO</p>
        <h1 className="mt-7 text-6xl font-black tracking-tight">Tu mundo digital,<br/><span className="text-violet-400">protegido.</span></h1>
        <p className="mt-5 max-w-lg text-zinc-300">Accede al catálogo de tecnología, promociones y recomendaciones con tu cuenta autenticada.</p>
        <img className="mt-7 max-h-64 w-full max-w-sm object-contain" src="/images/audifonos-pro.svg" alt="Audífonos NOVA TECH"/>
        <p className="mt-6 text-sm text-zinc-400">ReactJS · Django REST Framework · JSON Web Token</p>
      </div>
    </section>
    <section className="flex items-center justify-center p-5 sm:p-10">
      <div className="w-full max-w-md rounded-3xl border border-white/10 bg-white p-7 text-zinc-950 shadow-2xl sm:p-10">
        <p className="text-2xl font-black tracking-tight">NOVA<span className="text-violet-600">.</span>TECH</p>
        <p className="mt-6 text-xs font-bold uppercase tracking-widest text-violet-600">Laboratorio 15 · Seguridad JWT</p>
        <h2 className="mt-2 text-3xl font-black">Iniciar sesión</h2>
        <p className="mt-2 text-sm text-zinc-500">Ingresa tus credenciales para acceder a la tienda.</p>
        {aviso && <p role="status" className="mt-5 rounded-xl bg-violet-50 p-3 text-sm text-violet-800">{aviso}</p>}
        {error && <p role="alert" className="mt-5 rounded-xl bg-rose-50 p-3 text-sm text-rose-700">{error}</p>}
        <form className="mt-6 space-y-5" onSubmit={ingresar}>
          <div><label htmlFor="usuario" className="mb-2 block text-sm font-semibold">Usuario</label><input id="usuario" required autoComplete="username" value={usuario} onChange={e => setUsuario(e.target.value)} className="w-full rounded-xl border border-zinc-300 px-4 py-3 focus:outline-violet-500" placeholder="Tu usuario"/></div>
          <div><label htmlFor="password" className="mb-2 block text-sm font-semibold">Contraseña</label><input id="password" required type={mostrar ? "text" : "password"} autoComplete="current-password" value={password} onChange={e => setPassword(e.target.value)} className="w-full rounded-xl border border-zinc-300 px-4 py-3 focus:outline-violet-500"/><label className="mt-2 flex items-center gap-2 text-sm text-zinc-600"><input type="checkbox" checked={mostrar} onChange={e => setMostrar(e.target.checked)}/> Mostrar contraseña</label></div>
          <button type="submit" disabled={cargando} className="w-full rounded-xl bg-violet-600 px-4 py-3 font-bold text-white hover:bg-violet-700 disabled:opacity-60">{cargando ? "Validando..." : "Ingresar a NOVA TECH"}</button>
        </form>
        <p className="mt-6 text-center text-xs text-zinc-500">Acceso restringido · Sesión temporal de 15 minutos</p>
      </div>
    </section>
  </main>
}
