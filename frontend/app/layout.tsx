import "./styles/globals.css";

export const metadata = {
  title: "AI Fashion Platform",
  description: "Personalized & Sustainable Styling",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-background text-foreground">
        {children}
      </body>
    </html>
  );
}
