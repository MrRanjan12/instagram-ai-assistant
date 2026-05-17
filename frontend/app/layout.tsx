import "./globals.css";
import { Toaster } from "react-hot-toast";

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark">
      <body className="bg-(--color-bg-base) text-(--color-text-primary) antialiased">
        
        {children}

        <Toaster
          position="top-right"
          toastOptions={{
            style: {
              background: "#1a1d26",
              color: "#fff",
              border: "1px solid #2a2f3a",
            },
          }}
        />
      </body>
    </html>
  );
}