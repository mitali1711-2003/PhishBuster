/**
 * AuthContext.jsx - Authentication State Management
 * ==================================================
 * Provides login/logout/signup functions and user state
 * to all components via React Context.
 *
 * Usage in any component:
 *   const { user, login, logout, isAuthenticated } = useAuth()
 */

import { createContext, useContext, useState, useEffect } from 'react'
import api from '../api/axios'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [token, setToken] = useState(null)
  const [loading, setLoading] = useState(true)

  // On mount, check if user is already logged in (from localStorage)
  useEffect(() => {
    const savedToken = localStorage.getItem('phishbuster_token')
    const savedUser = localStorage.getItem('phishbuster_user')

    if (savedToken && savedUser) {
      setToken(savedToken)
      setUser(JSON.parse(savedUser))
    }
    setLoading(false)
  }, [])

  const login = async (email, password) => {
    const res = await api.post('/auth/login', { email, password })
    const { access_token, user: userData } = res.data

    // Save to state and localStorage
    setToken(access_token)
    setUser(userData)
    localStorage.setItem('phishbuster_token', access_token)
    localStorage.setItem('phishbuster_user', JSON.stringify(userData))

    return userData
  }

  const signup = async (name, email, password) => {
    const res = await api.post('/auth/signup', { name, email, password })
    return res.data
  }

  const logout = () => {
    setToken(null)
    setUser(null)
    localStorage.removeItem('phishbuster_token')
    localStorage.removeItem('phishbuster_user')
  }

  const value = {
    user,
    token,
    loading,
    isAuthenticated: !!token,
    login,
    signup,
    logout,
  }

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used inside <AuthProvider>')
  }
  return context
}
