import type { Metadata } from 'next';
import { AdSenseScript } from '@/components/Adsense';
import { Analytics } from '@vercel/analytics/react';
import EngagementPrompt from '@/components/EngagementPrompt';
import './globals.css';

export const metadata: Metadata = {
  title: {
    default: 'DailyTrend — L\'actualité Tech, Crypto, IA, Gaming & Bien-être',
    template: '%s | DailyTrend',
  },
  description: 'Votre source quotidienne d\'actualités : Intelligence Artificielle, Crypto & Blockchain, Cybersécurité, Bien-être & Biohacking, Gaming & E-sport, Finance & Business.',
  metadataBase: new URL('https://www.dailytrend.fr'),
  openGraph: {
    type: 'website',
    locale: 'fr_FR',
    url: 'https://www.dailytrend.fr',
    siteName: 'DailyTrend',
    title: 'DailyTrend — L\'actualité Tech, Crypto, IA, Gaming & Bien-être',
    description: 'Votre source quotidienne d\'actualités : IA, Crypto, Cybersécurité, Bien-être, Gaming.',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'DailyTrend',
    description: 'L\'actualité Tech, Crypto, IA, Gaming & Bien-être',
  },
  robots: { index: true, follow: true },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fr">
      <head>
        <link rel="icon" href="/logo-header.png" />
        <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
        <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
        <link rel="manifest" href="/manifest.json" />
        <meta name="theme-color" content="#f07000" />
        <meta name="mobile-web-app-capable" content="yes" />
        <meta name="apple-mobile-web-app-capable" content="yes" />
        <meta name="apple-mobile-web-app-status-bar-style" content="default" />
        <meta name="apple-mobile-web-app-title" content="DailyTrend" />
        <meta name="application-name" content="DailyTrend" />
        <meta name="msapplication-TileColor" content="#f07000" />
        <meta name="msapplication-TileImage" content="/icon-512x512.png" />
      </head>
      <body className="min-h-screen flex flex-col">
        <AdSenseScript />
        {children}
        <EngagementPrompt />
        <Analytics />
      </body>
    </html>
  );
}
