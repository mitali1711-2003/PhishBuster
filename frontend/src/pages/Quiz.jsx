/**
 * Quiz - Interactive phishing awareness quiz with scoring
 */
import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import api from '../api/axios'
import TiltCard from '../components/common/TiltCard'
import Spinner from '../components/common/Spinner'

export default function Quiz() {
  const { t } = useTranslation()
  const [questions, setQuestions] = useState([])
  const [current, setCurrent] = useState(0)
  const [answers, setAnswers] = useState({})
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [started, setStarted] = useState(false)

  const startQuiz = async () => {
    setLoading(true)
    setResults(null)
    setAnswers({})
    setCurrent(0)
    try {
      const res = await api.get('/quiz/questions?count=10')
      setQuestions(res.data.questions)
      setStarted(true)
    } catch (err) {
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const selectAnswer = (questionId, option) => {
    setAnswers({ ...answers, [questionId]: option })
  }

  const submitQuiz = async () => {
    setLoading(true)
    const formatted = Object.entries(answers).map(([qid, sel]) => ({
      question_id: parseInt(qid),
      selected: sel,
    }))
    try {
      const res = await api.post('/quiz/submit', { answers: formatted })
      setResults(res.data)
    } catch (err) {
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const getScoreMessage = (pct) => {
    if (pct >= 90) return t('quiz.excellent')
    if (pct >= 70) return t('quiz.good')
    if (pct >= 50) return t('quiz.average')
    return t('quiz.needsWork')
  }

  const getScoreColor = (pct) => {
    if (pct >= 90) return 'text-phish-green'
    if (pct >= 70) return 'text-phish-cyan'
    if (pct >= 50) return 'text-yellow-400'
    return 'text-phish-red'
  }

  // Not started yet
  if (!started) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-16 text-center">
        <div className="text-6xl mb-6">{'\uD83C\uDFAF'}</div>
        <h2 className="text-3xl font-bold gradient-text mb-3">{t('quiz.title')}</h2>
        <p className="text-phish-muted mb-8 max-w-md mx-auto">{t('quiz.subtitle')}</p>
        <button
          onClick={startQuiz}
          disabled={loading}
          className="px-8 py-3 rounded-xl btn-gradient text-white font-semibold text-lg shadow-[0_4px_20px_rgba(123,47,255,0.3)] hover:-translate-y-0.5 active:scale-[0.98] transition-all"
        >
          {loading ? 'Loading...' : t('quiz.startBtn')}
        </button>
      </div>
    )
  }

  // Show results
  if (results) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-10">
        <div className="animate-fadeIn3D bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-8 text-center shadow-[0_8px_32px_rgba(0,0,0,0.3)] mb-6">
          <div className="text-5xl mb-4">{results.percentage >= 70 ? '\uD83C\uDF89' : '\uD83D\uDCDA'}</div>
          <h3 className="text-xl font-semibold text-white mb-2">{t('quiz.score')}</h3>
          <div className={`text-5xl font-bold mb-2 ${getScoreColor(results.percentage)}`}>
            {results.score}/{results.total}
          </div>
          <p className="text-lg text-phish-muted mb-1">{results.percentage}%</p>
          <p className="text-phish-muted">{getScoreMessage(results.percentage)}</p>

          <button
            onClick={startQuiz}
            className="mt-6 px-6 py-2 rounded-xl btn-gradient text-white font-medium hover:-translate-y-0.5 transition-all"
          >
            {t('quiz.tryAgain')}
          </button>
        </div>

        {/* Detailed results */}
        <div className="space-y-3">
          {results.results.map((r, i) => {
            const q = questions.find(q => q.id === r.question_id)
            return (
              <div key={i} className={`bg-phish-card backdrop-blur-md border rounded-2xl p-5 ${
                r.is_correct ? 'border-phish-green/30' : 'border-phish-red/30'
              }`}>
                <div className="flex items-start gap-2 mb-2">
                  <span>{r.is_correct ? '\u2705' : '\u274C'}</span>
                  <p className="text-white text-sm font-medium">{q?.question}</p>
                </div>
                <p className={`text-xs ml-7 ${r.is_correct ? 'text-phish-green' : 'text-phish-red'}`}>
                  {r.is_correct ? t('quiz.correct') : `${t('quiz.incorrect')} — Correct: ${r.correct.toUpperCase()}`}
                </p>
                <p className="text-xs text-phish-muted ml-7 mt-1">
                  <span className="font-medium text-gray-400">{t('quiz.explanation')}:</span> {r.explanation}
                </p>
              </div>
            )
          })}
        </div>
      </div>
    )
  }

  // Quiz in progress
  const q = questions[current]
  if (!q) return <Spinner />

  return (
    <div className="max-w-2xl mx-auto px-4 py-10">
      {/* Progress */}
      <div className="text-center text-sm text-phish-muted mb-2">
        {t('quiz.question')} {current + 1} {t('quiz.of')} {questions.length}
      </div>
      <div className="h-2 bg-[rgba(30,30,60,0.8)] rounded-full overflow-hidden mb-8 max-w-md mx-auto">
        <div
          className="h-full rounded-full btn-gradient transition-all duration-500"
          style={{ width: `${((current + 1) / questions.length) * 100}%` }}
        />
      </div>

      {/* Question Card */}
      <TiltCard className="bg-phish-card backdrop-blur-md border border-phish-border rounded-2xl p-8 shadow-[0_8px_32px_rgba(0,0,0,0.3)]">
        <p className="text-white font-medium text-lg mb-6 leading-relaxed">{q.question}</p>

        <div className="space-y-3">
          {Object.entries(q.options).map(([key, value]) => (
            <button
              key={key}
              onClick={() => selectAnswer(q.id, key)}
              className={`w-full text-left px-5 py-3 rounded-xl border-2 transition-all text-sm ${
                answers[q.id] === key
                  ? 'border-phish-cyan bg-phish-cyan/10 text-white'
                  : 'border-phish-input-border text-gray-300 hover:border-phish-purple/40 hover:bg-white/3'
              }`}
            >
              <span className="font-semibold text-phish-cyan mr-2">{key.toUpperCase()}.</span>
              {value}
            </button>
          ))}
        </div>

        {/* Navigation */}
        <div className="flex justify-between mt-6">
          <button
            onClick={() => setCurrent(Math.max(0, current - 1))}
            disabled={current === 0}
            className="px-4 py-2 rounded-lg text-sm text-gray-400 hover:text-white disabled:opacity-30 transition-all"
          >
            Previous
          </button>

          {current < questions.length - 1 ? (
            <button
              onClick={() => setCurrent(current + 1)}
              disabled={!answers[q.id]}
              className="px-6 py-2 rounded-xl btn-gradient text-white font-medium disabled:opacity-50 hover:-translate-y-0.5 transition-all"
            >
              {t('quiz.nextBtn')}
            </button>
          ) : (
            <button
              onClick={submitQuiz}
              disabled={Object.keys(answers).length < questions.length || loading}
              className="px-6 py-2 rounded-xl btn-gradient text-white font-medium disabled:opacity-50 hover:-translate-y-0.5 transition-all"
            >
              {loading ? 'Submitting...' : t('quiz.submitBtn')}
            </button>
          )}
        </div>
      </TiltCard>
    </div>
  )
}
