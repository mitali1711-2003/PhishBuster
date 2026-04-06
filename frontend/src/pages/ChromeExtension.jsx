/**
 * ChromeExtension - Concept/info page about a future Chrome extension
 */
import { useTranslation } from 'react-i18next'
import TiltCard from '../components/common/TiltCard'

export default function ChromeExtension() {
  const { t } = useTranslation()

  const features = [
    { icon: '\uD83D\uDD17', title: t('extension.feature1Title'), desc: t('extension.feature1Desc') },
    { icon: '\uD83D\uDD0D', title: t('extension.feature2Title'), desc: t('extension.feature2Desc') },
    { icon: '\uD83D\uDD14', title: t('extension.feature3Title'), desc: t('extension.feature3Desc') },
    { icon: '\uD83D\uDCE7', title: t('extension.feature4Title'), desc: t('extension.feature4Desc') },
  ]

  return (
    <div className="max-w-3xl mx-auto px-4 py-10">
      <div className="text-center mb-10">
        <div className="text-5xl mb-4">{'\uD83E\uDDE9'}</div>
        <h2 className="text-3xl font-bold gradient-text mb-3">{t('extension.title')}</h2>
        <p className="text-phish-muted max-w-xl mx-auto">{t('extension.subtitle')}</p>
      </div>

      {/* Feature cards */}
      <div className="grid md:grid-cols-2 gap-5 mb-8">
        {features.map((f, i) => (
          <TiltCard key={i} className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-6 shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
            <div className="text-3xl mb-3">{f.icon}</div>
            <h3 className="text-white font-semibold mb-2">{f.title}</h3>
            <p className="text-phish-muted text-sm leading-relaxed">{f.desc}</p>
          </TiltCard>
        ))}
      </div>

      {/* Architecture diagram */}
      <div className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-6 shadow-[0_8px_32px_rgba(0,0,0,0.3)] mb-6">
        <h3 className="text-white font-semibold mb-4">How it would work</h3>
        <div className="flex items-center justify-center gap-4 flex-wrap text-center">
          {[
            { label: 'Content Script', sub: 'Scans page links' },
            { label: 'Background Worker', sub: 'Calls PhishBuster API' },
            { label: 'Popup UI', sub: 'Shows results' },
            { label: 'Badge Counter', sub: 'Risk count' },
          ].map((step, i) => (
            <div key={i} className="flex items-center gap-3">
              <div className="bg-phish-purple/20 border border-phish-purple/30 rounded-xl px-4 py-3 min-w-[140px]">
                <p className="text-phish-cyan text-sm font-medium">{step.label}</p>
                <p className="text-gray-500 text-xs mt-0.5">{step.sub}</p>
              </div>
              {i < 3 && <span className="text-phish-cyan text-xl hidden sm:block">{'\u2192'}</span>}
            </div>
          ))}
        </div>
      </div>

      {/* Note */}
      <div className="bg-phish-cyan/5 border border-phish-cyan/20 rounded-2xl p-5 text-center">
        <p className="text-phish-cyan text-sm">{'\uD83D\uDCA1'} {t('extension.note')}</p>
      </div>
    </div>
  )
}
