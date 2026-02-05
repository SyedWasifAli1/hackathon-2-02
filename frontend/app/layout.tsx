import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import AuthProviderWrapper from "@/components/providers/auth-provider-wrapper";

const inter = Inter({
  variable: "--font-inter",
  subsets: ["latin"],
  display: "swap",
});

export const metadata: Metadata = {
  title: {
    default: "Todo Web App",
    template: "%s | Todo Web App",
  },
  description: "A modern todo application with Arctic Frost styling and secure authentication",
  keywords: ["todo", "task management", "productivity", "arctic frost", "nextjs"],
  authors: [{ name: "Todo App Team" }],
  creator: "Todo App Team",
  publisher: "Todo App Team",
  formatDetection: {
    email: false,
    address: false,
    telephone: false,
  },
  openGraph: {
    type: "website",
    locale: "en_US",
    url: "https://todo-app.example.com",
    title: "Todo Web App",
    description: "A modern todo application with Arctic Frost styling and secure authentication",
    siteName: "Todo Web App",
  },
  twitter: {
    card: "summary_large_image",
    title: "Todo Web App",
    description: "A modern todo application with Arctic Frost styling and secure authentication",
  },
  icons: {
    icon: "/favicon.ico",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body
        className={`${inter.variable} bg-gradient-to-br from-[#d4e4f7] to-[#fafafa] min-h-screen antialiased`}
      >
        <AuthProviderWrapper>
          <main>
            {children}
          </main>
        </AuthProviderWrapper>
      </body>
    </html>
  );
}