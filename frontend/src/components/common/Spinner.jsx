/**
 * Spinner - Loading animation
 */
export default function Spinner({ text = 'Loading...' }) {
  return (
    <div className="text-center py-8">
      <div className="w-12 h-12 border-4 border-phish-purple/20 border-t-phish-cyan rounded-full animate-spin mx-auto mb-3 shadow-[0_0_20px_rgba(0,212,255,0.2)]" />
      <p className="text-phish-muted text-sm">{text}</p>
    </div>
  )
}
