/**
 * AnimatedBackground - Floating orbs + grid overlay
 * Renders the vibrant animated background behind all pages.
 */
export default function AnimatedBackground() {
  return (
    <>
      {/* Floating gradient orbs */}
      <div className="fixed inset-0 -z-10 overflow-hidden">
        <div className="bg-orb" />
        <div className="bg-orb" />
        <div className="bg-orb" />
        <div className="bg-orb" />
      </div>
      {/* Perspective grid overlay */}
      <div className="bg-grid fixed inset-0 -z-10" />
    </>
  )
}
