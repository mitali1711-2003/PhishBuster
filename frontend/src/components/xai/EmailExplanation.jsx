/**
 * EmailExplanation - Shows AI explanation for email predictions
 * Displays suspicious/safe keyword tags and summary.
 */
import { useTranslation } from 'react-i18next'

export default function EmailExplanation({ explanation, isSafe }) {
  const { t } = useTranslation()
  if (!explanation) return null

  return (
    <div className="animate-fadeIn3D space-y-4 mt-6">
      {/* Summary */}
      <div className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-5">
        <div className="flex items-center gap-2 mb-2">
          <span className="text-xl">{isSafe ? '\uD83D\uDD0D' : '\uD83D\uDEA8'}</span>
          <h3 className="text-phish-cyan font-semibold text-lg">{t('xai.aiExplanation')}</h3>
        </div>
        <p className="text-gray-300 text-sm leading-relaxed">{explanation.summary}</p>
      </div>

      {/* Suspicious keywords */}
      {explanation.suspicious_words?.length > 0 && (
        <div className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-5">
          <h4 className="text-gray-400 text-xs uppercase tracking-wider mb-3 font-medium">
            {t('xai.suspiciousKeywords')}
          </h4>
          <div className="flex flex-wrap gap-2">
            {explanation.suspicious_words.map((w, i) => (
              <span
                key={i}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-sm font-medium bg-phish-red/15 border border-phish-red/40 text-[#ff6b81] hover:scale-105 transition-transform shadow-[0_2px_10px_rgba(255,71,87,0.1)]"
              >
                {w.word}
                <span className="text-[10px] opacity-70 font-semibold">+{Math.abs(w.score).toFixed(2)}</span>
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Safe keywords */}
      {explanation.safe_words?.length > 0 && (
        <div className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-5">
          <h4 className="text-gray-400 text-xs uppercase tracking-wider mb-3 font-medium">
            {t('xai.safeKeywords')}
          </h4>
          <div className="flex flex-wrap gap-2">
            {explanation.safe_words.map((w, i) => (
              <span
                key={i}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-sm font-medium bg-phish-green/12 border border-phish-green/35 text-phish-green hover:scale-105 transition-transform shadow-[0_2px_10px_rgba(0,212,142,0.1)]"
              >
                {w.word}
                <span className="text-[10px] opacity-70 font-semibold">{w.score.toFixed(2)}</span>
              </span>
            ))}
          </div>
        </div>
      )}

      {/* How it works */}
      <div className="bg-phish-card backdrop-blur-md border border-phish-cyan/20 rounded-2xl p-5">
        <h4 className="text-gray-400 text-xs uppercase tracking-wider mb-2 font-medium">
          {t('xai.howItWorks')}
        </h4>
        <p className="text-gray-500 text-sm leading-relaxed">{t('xai.howItWorksEmail')}</p>
      </div>
    </div>
  )
}
