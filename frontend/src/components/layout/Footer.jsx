import { useTranslation } from 'react-i18next'

export default function Footer() {
  const { t } = useTranslation()
  return (
    <footer className="text-center py-6 text-gray-500 text-sm mt-12 border-t border-phish-purple/15">
      {t('footer')}
    </footer>
  )
}
