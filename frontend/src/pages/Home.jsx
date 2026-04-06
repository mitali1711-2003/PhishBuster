/**
 * Home - Landing page with hero, stats, and feature cards.
 */
import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import api from '../api/axios'
import TiltCard from '../components/common/TiltCard'

export default function Home() {
  const { t } = useTranslation()
  const [stats, setStats] = useState({ total_scans: 0, phishing_detected: 0 })

  useEffect(() => {
    api.get('/stats').then(res => setStats(res.data)).catch(() => {})
  }, [])

  const features = [
    { icon: '\uD83D\uDD17', title: t('home.urlScanner'), desc: t('home.urlDesc'), link: '/url-checker' },
    { icon: '\uD83D\uDCE7', title: t('home.emailScanner'), desc: t('home.emailDesc'), link: '/email-checker' },
    { icon: '\uD83D\uDCCA', title: t('home.riskAnalysis'), desc: t('home.riskDesc'), link: '/url-checker' },
    { icon: '\uD83C\uDFAE', title: t('home.quizTitle'), desc: t('home.quizDesc'), link: '/quiz' },
  ]

  return (
    <div className="perspective-[1200px]">
      {/* Hero */}
      <section className="text-center pt-16 pb-10 px-4">
        <h1 className="text-4xl md:text-5xl font-bold gradient-text mb-4">
          {t('home.title')}
        </h1>
        <p className="text-lg text-phish-muted max-w-xl mx-auto leading-relaxed">
          {t('home.subtitle')}
        </p>
      </section>

      {/* Stats */}
      <section className="flex justify-center gap-6 px-4 flex-wrap">
        <TiltCard className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl px-10 py-6 text-center min-w-[200px] shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
          <span className="text-4xl font-bold text-phish-cyan block drop-shadow-[0_0_30px_rgba(0,212,255,0.4)]">
            {stats.total_scans}
          </span>
          <span className="text-sm text-phish-muted mt-1">{t('home.totalScans')}</span>
        </TiltCard>
        <TiltCard className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl px-10 py-6 text-center min-w-[200px] shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
          <span className="text-4xl font-bold text-phish-red block drop-shadow-[0_0_30px_rgba(255,71,87,0.4)]">
            {stats.phishing_detected}
          </span>
          <span className="text-sm text-phish-muted mt-1">{t('home.phishingDetected')}</span>
        </TiltCard>
      </section>

      {/* Feature Cards */}
      <section className="flex justify-center gap-6 px-4 py-12 flex-wrap">
        {features.map((f, i) => (
          <Link to={f.link} key={i}>
            <TiltCard className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-8 text-center w-[280px] shadow-[0_8px_32px_rgba(0,0,0,0.3)] hover:border-phish-cyan/40 hover:shadow-[0_20px_60px_rgba(0,212,255,0.15)] cursor-pointer group">
              <div className="text-4xl mb-3 group-hover:drop-shadow-[0_0_10px_rgba(0,212,255,0.3)] transition-all">
                {f.icon}
              </div>
              <h3 className="text-white font-semibold text-lg mb-2">{f.title}</h3>
              <p className="text-phish-muted text-sm leading-relaxed">{f.desc}</p>
            </TiltCard>
          </Link>
        ))}
      </section>
    </div>
  )
}
