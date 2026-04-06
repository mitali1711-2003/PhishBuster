/**
 * Navbar - Top navigation bar
 * Includes logo, nav links, language switcher, and auth buttons.
 */
import { Link, useLocation } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { useAuth } from '../../context/AuthContext'
import LangSwitcher from '../common/LangSwitcher'

export default function Navbar() {
  const { t } = useTranslation()
  const { isAuthenticated, user, logout } = useAuth()
  const location = useLocation()

  const isActive = (path) => location.pathname === path

  const linkClass = (path) =>
    `px-3 py-2 rounded-lg font-medium transition-all duration-300 ${
      isActive(path)
        ? 'text-phish-cyan bg-phish-cyan/10'
        : 'text-gray-400 hover:text-phish-cyan hover:bg-phish-cyan/10'
    }`

  return (
    <nav className="sticky top-0 z-50 bg-[rgba(10,10,30,0.7)] backdrop-blur-xl border-b border-phish-purple/20 shadow-[0_4px_30px_rgba(0,0,0,0.3)]">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 flex items-center justify-between h-16">
        {/* Logo */}
        <Link to="/" className="flex items-center gap-2 text-xl font-bold text-phish-cyan drop-shadow-[0_0_20px_rgba(0,212,255,0.5)]">
          <span className="text-2xl">&#x1F6E1;</span>
          PhishBuster
        </Link>

        {/* Nav Links */}
        <div className="hidden md:flex items-center gap-1">
          <Link to="/" className={linkClass('/')}>{t('nav.home')}</Link>
          <Link to="/url-checker" className={linkClass('/url-checker')}>{t('nav.urlChecker')}</Link>
          <Link to="/email-checker" className={linkClass('/email-checker')}>{t('nav.emailChecker')}</Link>
          <Link to="/quiz" className={linkClass('/quiz')}>{t('nav.quiz')}</Link>
          {isAuthenticated && (
            <Link to="/dashboard" className={linkClass('/dashboard')}>{t('nav.dashboard')}</Link>
          )}
          <Link to="/chrome-extension" className={linkClass('/chrome-extension')}>{t('nav.extension')}</Link>
        </div>

        {/* Right side: Language + Auth */}
        <div className="flex items-center gap-3">
          <LangSwitcher />
          {isAuthenticated ? (
            <div className="flex items-center gap-3">
              <span className="text-sm text-gray-400 hidden sm:block">{user?.name}</span>
              <button
                onClick={logout}
                className="px-3 py-1.5 text-sm rounded-lg border border-phish-red/30 text-phish-red hover:bg-phish-red/10 transition-all"
              >
                {t('nav.logout')}
              </button>
            </div>
          ) : (
            <div className="flex items-center gap-2">
              <Link
                to="/login"
                className="px-3 py-1.5 text-sm rounded-lg text-gray-400 hover:text-phish-cyan transition-all"
              >
                {t('nav.login')}
              </Link>
              <Link
                to="/signup"
                className="px-3 py-1.5 text-sm rounded-lg btn-gradient text-white font-medium"
              >
                {t('nav.signup')}
              </Link>
            </div>
          )}
        </div>
      </div>

      {/* Mobile nav */}
      <div className="md:hidden flex items-center gap-1 px-4 pb-3 overflow-x-auto">
        <Link to="/" className={linkClass('/') + ' text-sm whitespace-nowrap'}>{t('nav.home')}</Link>
        <Link to="/url-checker" className={linkClass('/url-checker') + ' text-sm whitespace-nowrap'}>{t('nav.urlChecker')}</Link>
        <Link to="/email-checker" className={linkClass('/email-checker') + ' text-sm whitespace-nowrap'}>{t('nav.emailChecker')}</Link>
        <Link to="/quiz" className={linkClass('/quiz') + ' text-sm whitespace-nowrap'}>{t('nav.quiz')}</Link>
      </div>
    </nav>
  )
}
