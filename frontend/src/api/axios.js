/**
 * axios.js - Configured Axios Instance
 * ======================================
 * Creates an Axios instance with:
 *   - Base URL pointing to our Flask API
 *   - Auto-attaches JWT token to every request (if logged in)
 */

import axios from 'axios'

const api = axios.create({
  baseURL: '/api', // Vite proxy forwards this to Flask
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor: attach JWT token if available
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('phishbuster_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Response interceptor: handle 401 (expired token)
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Token expired - clear stored auth
      localStorage.removeItem('phishbuster_token')
      localStorage.removeItem('phishbuster_user')
    }
    return Promise.reject(error)
  }
)

export default api
