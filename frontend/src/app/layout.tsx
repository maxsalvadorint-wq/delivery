import "./globals.css";

export const metadata = {
  title: "Delivery Huánuco",
  description:
    "Encuentra los mejores restaurantes de Huánuco"
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="es">
      <body>{children}</body>
    </html>
  );
}