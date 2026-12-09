import type { Metadata } from "next";
import { Cormorant_Garamond, DM_Sans, Playfair_Display } from "next/font/google";
import "./globals.css";

const cormorant = Cormorant_Garamond({
  subsets: ["latin"],
  variable: "--font-cormorant",
  weight: ["300", "400", "500", "600", "700"],
});

const dmSans = DM_Sans({
  subsets: ["latin"],
  variable: "--font-dm-sans",
  weight: ["400", "500", "700"],
});

const playfair = Playfair_Display({
  subsets: ["latin"],
  variable: "--font-playfair",
  weight: ["400", "500", "600", "700", "800", "900"],
});

import Navbar from "@/components/layout/Navbar";
import Footer from "@/components/layout/Footer";
import ChatWidget from "@/components/chatbot/ChatWidget";
import VoiceWidget from "@/components/chatbot/VoiceWidget";

export const metadata: Metadata = {
  title: "LuxeHomes | Premium Real Estate & AI Concierge",
  description: "Experience the pinnacle of luxury living with LuxeHomes. Personalized AI-driven property discovery and world-class service.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body
        className={`${cormorant.variable} ${dmSans.variable} ${playfair.variable} font-body antialiased bg-dark text-cream`}
      >
        <Navbar />
        <main>{children}</main>
        <Footer />
        <ChatWidget />
        <VoiceWidget />
      </body>
    </html>
  );
}
