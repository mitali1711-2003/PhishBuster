/**
 * UrlChecker - URL phishing scanner page
 */
import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import api from '../api/axios'
import TiltCard from '../components/common/TiltCard'
import Spinner from '../components/common/Spinner'
import RiskBar from '../components/common/RiskBar'
import UrlExplanation from '../components/xai/UrlExplanation'

export default function UrlChecker() {
  const { t } = useTranslation()
  const [url, setUrl] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  const handleScan = async () => {
    if (!url.trim()) { setError('Please enter a URL'); return }
    setError('')
    setLoading(true)
    setResult(null)

    try {
      const res = await api.post('/predict/url', { url: url.trim() })
      setResult(res.data)
    } catch (err) {
      setError(err.response?.data?.error || 'Error scanning URL')
    } finally {
      setLoading(false)
    }
  }

  const isSafe = result?.result === 'safe'

  return (
    <div className="max-w-2xl mx-auto px-4 py-10">
      <h2 className="text-center text-3xl font-bold text-white mb-1 drop-shadow-[0_0_30px_rgba(0,212,255,0.3)]">
        &#x1F517; {t('urlChecker.title')}
      </h2>
      <p className="text-center text-phish-muted mb-8">{t('urlChecker.subtitle')}</p>

      {/* Input */}
      <TiltCard className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-6 shadow-[0_8px_32px_rgba(0,0,0,0.3)] mb-6">
        <label className="block text-gray-400 font-medium mb-2 text-sm">{t('urlChecker.label')}</label>
        <input
          type="text"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleScan()}
          placeholder={t('urlChecker.placeholder')}
          className="w-full px-4 py-3 rounded-xl bg-phish-input-bg border-2 border-phish-input-border text-white outline-none focus:border-phish-cyan focus:shadow-[0_0_20px_rgba(0,212,255,0.15)] transition-all"
        />
        {error && <p className="text-phish-red text-sm mt-2">{error}</p>}
        <button
          onClick={handleScan}
          disabled={loading}
          className="w-full mt-4 py-3 rounded-xl btn-gradient btn-shine text-white font-semibold text-lg shadow-[0_4px_20px_rgba(123,47,255,0.3)] hover:shadow-[0_8px_30px_rgba(123,47,255,0.4)] hover:-translate-y-0.5 active:scale-[0.98] disabled:opacity-50 disabled:cursor-not-allowed transition-all"
        >
          {t('urlChecker.scanBtn')}
        </button>
      </TiltCard>

      {/* Loading */}
      {loading && <Spinner text={t('urlChecker.analyzing')} />}

      {/* Result */}
      {result && (
        <div className={`animate-fadeIn3D bg-phish-card backdrop-blur-md border-2 rounded-2xl p-8 text-center shadow-[0_8px_32px_rgba(0,0,0,0.3)] ${
          isSafe ? 'border-phish-green shadow-[0_8px_40px_rgba(0,212,142,0.15)]' : 'border-phish-red shadow-[0_8px_40px_rgba(255,71,87,0.15)]'
        }`}>
          <div className="text-5xl mb-3">{isSafe ? '\u2705' : '\u26A0\uFE0F'}</div>
          <h3 className={`text-2xl font-bold mb-1 ${isSafe ? 'text-phish-green drop-shadow-[0_0_30px_rgba(0,212,142,0.3)]' : 'text-phish-red drop-shadow-[0_0_30px_rgba(255,71,87,0.3)]'}`}>
            {isSafe ? t('result.safe') : t('result.phishing')}
          </h3>

          <div className="flex justify-center gap-8 mt-4">
            <div className="text-center">
              <div className="text-2xl font-bold text-phish-cyan drop-shadow-[0_0_20px_rgba(0,212,255,0.3)]">{result.confidence}%</div>
              <div className="text-xs text-phish-muted mt-1">{t('result.confidence')}</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-phish-cyan drop-shadow-[0_0_20px_rgba(0,212,255,0.3)]">{result.risk_score}%</div>
              <div className="text-xs text-phish-muted mt-1">{t('result.riskScore')}</div>
            </div>
          </div>

          <RiskBar riskScore={result.risk_score} />
        </div>
      )}

      {/* XAI Explanation */}
      {result && <UrlExplanation explanation={result.explanation} isSafe={isSafe} />}
    </div>
  )
}
