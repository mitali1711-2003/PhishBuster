/**
 * UrlExplanation - Shows AI explanation for URL predictions
 * Displays feature importance bars and suspicious feature flags.
 */
import { useTranslation } from 'react-i18next'

export default function UrlExplanation({ explanation, isSafe }) {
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

      {/* Feature importance bars */}
      <div className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-5">
        <h4 className="text-gray-400 text-xs uppercase tracking-wider mb-4 font-medium">
          {t('xai.featureAnalysis')}
        </h4>
        <div className="space-y-1">
          {explanation.features?.map((feat, i) => {
            const barWidth = Math.max(feat.impact * 100 * 3, 2)
            return (
              <div key={i}>
                <div className={`flex items-center gap-3 px-2 py-1 rounded-lg ${feat.suspicious ? 'bg-phish-red/8' : ''}`}>
                  <span className="min-w-[140px] text-xs text-gray-300 shrink-0">
                    {feat.feature} {feat.suspicious && '\u26A0\uFE0F'}
                  </span>
                  <div className="flex-1 h-2 bg-[rgba(30,30,60,0.8)] rounded overflow-hidden">
                    <div
                      className={`h-full rounded ${feat.suspicious ? 'xai-bar-danger' : 'xai-bar-safe'}`}
                      style={{ width: `${barWidth}%`, transition: 'width 0.8s ease' }}
                    />
                  </div>
                  <span className="min-w-[45px] text-right text-xs text-phish-muted font-semibold">
                    {(feat.impact * 100).toFixed(1)}%
                  </span>
                </div>
                {feat.suspicious && (
                  <p className="text-xs text-phish-red/80 italic pl-[156px] pb-1">{feat.reason}</p>
                )}
              </div>
            )
          })}
        </div>
      </div>

      {/* How it works */}
      <div className="bg-phish-card backdrop-blur-md border border-phish-cyan/20 rounded-2xl p-5">
        <h4 className="text-gray-400 text-xs uppercase tracking-wider mb-2 font-medium">
          {t('xai.howItWorks')}
        </h4>
        <p className="text-gray-500 text-sm leading-relaxed">{t('xai.howItWorksUrl')}</p>
      </div>
    </div>
  )
}
