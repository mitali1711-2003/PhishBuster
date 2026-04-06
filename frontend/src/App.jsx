/**
 * App.jsx - Root Component
 * ========================
 * Sets up routing, auth context, and i18n.
 * All pages are wrapped with the animated background, navbar, and footer.
 */
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { AuthProvider } from './context/AuthContext'
import './i18n/i18n'

// Layout
import AnimatedBackground from './components/layout/AnimatedBackground'
import Navbar from './components/layout/Navbar'
import Footer from './components/layout/Footer'
import ProtectedRoute from './components/layout/ProtectedRoute'

// Pages
import Home from './pages/Home'
import UrlChecker from './pages/UrlChecker'
import EmailChecker from './pages/EmailChecker'
import Login from './pages/Login'
import Signup from './pages/Signup'
import Dashboard from './pages/Dashboard'
import Quiz from './pages/Quiz'
import ChromeExtension from './pages/ChromeExtension'

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <div className="min-h-screen flex flex-col">
          <AnimatedBackground />
          <Navbar />

          <main className="flex-1">
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/url-checker" element={<UrlChecker />} />
              <Route path="/email-checker" element={<EmailChecker />} />
              <Route path="/login" element={<Login />} />
              <Route path="/signup" element={<Signup />} />
              <Route path="/quiz" element={<Quiz />} />
              <Route path="/chrome-extension" element={<ChromeExtension />} />
              <Route
                path="/dashboard"
                element={
                  <ProtectedRoute>
                    <Dashboard />
                  </ProtectedRoute>
                }
              />
            </Routes>
          </main>

          <Footer />
        </div>
      </BrowserRouter>
    </AuthProvider>
  )
}
