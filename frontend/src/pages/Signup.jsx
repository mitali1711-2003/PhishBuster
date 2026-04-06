/**
 * Signup - User registration page
 */
import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { useAuth } from '../context/AuthContext'
import TiltCard from '../components/common/TiltCard'

export default function Signup() {
  const { t } = useTranslation()
  const { signup } = useAuth()
  const navigate = useNavigate()

  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    setLoading(true)

    try {
      await signup(name, email, password)
      navigate('/login')
    } catch (err) {
      setError(err.response?.data?.error || 'Signup failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-md mx-auto px-4 py-16">
      <TiltCard className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-8 shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
        <h2 className="text-2xl font-bold text-white text-center mb-1">{t('auth.signupTitle')}</h2>
        <p className="text-phish-muted text-center text-sm mb-6">{t('auth.signupSubtitle')}</p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-gray-400 text-sm mb-1">{t('auth.name')}</label>
            <input
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              required
              className="w-full px-4 py-3 rounded-xl bg-phish-input-bg border-2 border-phish-input-border text-white outline-none focus:border-phish-cyan transition-all"
            />
          </div>
          <div>
            <label className="block text-gray-400 text-sm mb-1">{t('auth.email')}</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
              className="w-full px-4 py-3 rounded-xl bg-phish-input-bg border-2 border-phish-input-border text-white outline-none focus:border-phish-cyan transition-all"
            />
          </div>
          <div>
            <label className="block text-gray-400 text-sm mb-1">{t('auth.password')}</label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
              minLength={6}
              className="w-full px-4 py-3 rounded-xl bg-phish-input-bg border-2 border-phish-input-border text-white outline-none focus:border-phish-cyan transition-all"
            />
          </div>

          {error && <p className="text-phish-red text-sm">{error}</p>}

          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 rounded-xl btn-gradient text-white font-semibold shadow-[0_4px_20px_rgba(123,47,255,0.3)] hover:-translate-y-0.5 active:scale-[0.98] disabled:opacity-50 transition-all"
          >
            {loading ? 'Creating account...' : t('auth.signupBtn')}
          </button>
        </form>

        <p className="text-center text-phish-muted text-sm mt-6">
          {t('auth.hasAccount')}{' '}
          <Link to="/login" className="text-phish-cyan hover:underline">{t('nav.login')}</Link>
        </p>
      </TiltCard>
    </div>
  )
}
