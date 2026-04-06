/**
 * Dashboard - User's scan history and personal stats
 */
import { useState, useEffect } from 'react'
import { useTranslation } from 'react-i18next'
import api from '../api/axios'
import TiltCard from '../components/common/TiltCard'
import Spinner from '../components/common/Spinner'

export default function Dashboard() {
  const { t } = useTranslation()
  const [stats, setStats] = useState(null)
  const [scans, setScans] = useState([])
  const [loading, setLoading] = useState(true)
  const [page, setPage] = useState(1)
  const [totalPages, setTotalPages] = useState(1)

  const fetchData = async () => {
    setLoading(true)
    try {
      const [statsRes, historyRes] = await Promise.all([
        api.get('/stats'),
        api.get(`/history?page=${page}&per_page=10`),
      ])
      setStats(statsRes.data)
      setScans(historyRes.data.scans)
      setTotalPages(historyRes.data.pages)
    } catch (err) {
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => { fetchData() }, [page])

  const handleDelete = async (id) => {
    try {
      await api.delete(`/history/${id}`)
      fetchData()
    } catch (err) {
      console.error(err)
    }
  }

  if (loading) return <Spinner />

  const userStats = stats?.user_scans || { total: 0, phishing: 0, safe: 0 }

  return (
    <div className="max-w-4xl mx-auto px-4 py-10">
      <h2 className="text-3xl font-bold text-white text-center mb-8 drop-shadow-[0_0_30px_rgba(0,212,255,0.3)]">
        {t('dashboard.title')}
      </h2>

      {/* Stats Cards */}
      <div className="flex justify-center gap-4 flex-wrap mb-10">
        {[
          { label: t('dashboard.yourScans'), value: userStats.total, color: 'text-phish-cyan' },
          { label: t('dashboard.yourPhishing'), value: userStats.phishing, color: 'text-phish-red' },
          { label: t('dashboard.yourSafe'), value: userStats.safe, color: 'text-phish-green' },
        ].map((s, i) => (
          <TiltCard key={i} className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl px-8 py-5 text-center min-w-[160px] shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
            <span className={`text-3xl font-bold block ${s.color}`}>{s.value}</span>
            <span className="text-xs text-phish-muted mt-1">{s.label}</span>
          </TiltCard>
        ))}
      </div>

      {/* Scan History Table */}
      <div className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-6 shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
        <h3 className="text-lg font-semibold text-white mb-4">{t('dashboard.scanHistory')}</h3>

        {scans.length === 0 ? (
          <p className="text-phish-muted text-center py-8">{t('dashboard.noHistory')}</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="text-gray-400 text-xs uppercase border-b border-phish-border">
                  <th className="py-2 text-left">{t('dashboard.type')}</th>
                  <th className="py-2 text-left">{t('dashboard.input')}</th>
                  <th className="py-2 text-left">{t('dashboard.resultLabel')}</th>
                  <th className="py-2 text-left">{t('dashboard.confidenceLabel')}</th>
                  <th className="py-2 text-left">{t('dashboard.date')}</th>
                  <th className="py-2"></th>
                </tr>
              </thead>
              <tbody>
                {scans.map((scan) => (
                  <tr key={scan.id} className="border-b border-phish-border/50 hover:bg-white/3 transition-colors">
                    <td className="py-3">
                      <span className="px-2 py-0.5 rounded text-xs font-medium bg-phish-purple/20 text-phish-cyan">
                        {scan.scan_type.toUpperCase()}
                      </span>
                    </td>
                    <td className="py-3 max-w-[200px] truncate text-gray-300" title={scan.input_text}>
                      {scan.input_text}
                    </td>
                    <td className="py-3">
                      <span className={`font-semibold ${scan.result === 'safe' ? 'text-phish-green' : 'text-phish-red'}`}>
                        {scan.result === 'safe' ? '\u2705 Safe' : '\u26A0\uFE0F Phishing'}
                      </span>
                    </td>
                    <td className="py-3 text-phish-cyan">{scan.confidence}%</td>
                    <td className="py-3 text-gray-500 text-xs">
                      {new Date(scan.created_at).toLocaleDateString()}
                    </td>
                    <td className="py-3">
                      <button
                        onClick={() => handleDelete(scan.id)}
                        className="text-phish-red/60 hover:text-phish-red text-xs transition-colors"
                      >
                        {t('dashboard.delete')}
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {/* Pagination */}
        {totalPages > 1 && (
          <div className="flex justify-center gap-2 mt-4">
            {Array.from({ length: totalPages }, (_, i) => (
              <button
                key={i}
                onClick={() => setPage(i + 1)}
                className={`px-3 py-1 rounded text-sm transition-all ${
                  page === i + 1
                    ? 'bg-phish-purple/30 text-phish-cyan'
                    : 'text-gray-500 hover:text-white hover:bg-white/5'
                }`}
              >
                {i + 1}
              </button>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
