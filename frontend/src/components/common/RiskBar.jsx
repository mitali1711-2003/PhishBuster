/**
 * RiskBar - Visual risk level indicator
 * Shows a gradient bar from green (safe) to red (dangerous).
 */
import { useTranslation } from 'react-i18next'

export default function RiskBar({ riskScore = 0 }) {
  const { t } = useTranslation()

  return (
    <div className="mt-4 max-w-[400px] mx-auto">
      <div className="flex justify-between text-xs text-phish-muted mb-1">
        <span>{t('result.safeLabel')}</span>
        <span>{riskScore}%</span>
        <span>{t('result.dangerLabel')}</span>
      </div>
      <div className="h-3 bg-[rgba(30,30,60,0.8)] rounded-full overflow-hidden shadow-inner">
        <div
          className="h-full rounded-full risk-gradient transition-all duration-1000 ease-out shadow-[0_0_10px_rgba(255,71,87,0.3)]"
          style={{ width: `${riskScore}%` }}
        />
      </div>
    </div>
  )
}
