/**
 * i18n.js - Internationalization Setup
 * ======================================
 * Configures react-i18next for multilingual support.
 * Supports: English (en), Hindi (hi), Marathi (mr)
 */

import i18n from 'i18next'
import { initReactI18next } from 'react-i18next'

import en from './locales/en.json'
import hi from './locales/hi.json'
import mr from './locales/mr.json'

i18n.use(initReactI18next).init({
  resources: {
    en: { translation: en },
    hi: { translation: hi },
    mr: { translation: mr },
  },
  lng: 'en',          // Default language
  fallbackLng: 'en',  // Fallback if translation missing
  interpolation: {
    escapeValue: false, // React already escapes
  },
})

export default i18n
