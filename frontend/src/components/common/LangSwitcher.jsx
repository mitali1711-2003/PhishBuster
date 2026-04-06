/**
 * LangSwitcher - Toggle between EN / HI / MR
 */
import { useTranslation } from 'react-i18next'

const LANGS = [
  { code: 'en', label: 'EN' },
  { code: 'hi', label: 'HI' },
  { code: 'mr', label: 'MR' },
]

export default function LangSwitcher() {
  const { i18n } = useTranslation()

  return (
    <div className="flex rounded-lg overflow-hidden border border-phish-purple/20">
      {LANGS.map((lang) => (
        <button
          key={lang.code}
          onClick={() => i18n.changeLanguage(lang.code)}
          className={`px-2 py-1 text-xs font-medium transition-all ${
            i18n.language === lang.code
              ? 'bg-phish-purple/30 text-phish-cyan'
              : 'text-gray-500 hover:text-gray-300 hover:bg-white/5'
          }`}
        >
          {lang.label}
        </button>
      ))}
    </div>
  )
}
