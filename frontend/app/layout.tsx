import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "IMPERION AI | Boshqaruv markazi",
  description:
    "IMPERION AI — sun’iy intellekt asosidagi korporativ boshqaruv platformasi.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="uz">
      <body>{children}</body>
    </html>
  );
}
