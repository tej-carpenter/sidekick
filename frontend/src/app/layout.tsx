// Metadata removed
// @ts-ignore
import "@fontsource/inter";
// @ts-ignore
import "@fontsource/geist-sans";
import { Providers } from "@/components/providers";
import { cn } from "@/lib/utils";

// Removed Next.js font configs


export const title = "Sidekick | AI Assistant";
export const description = "Your personalized academic advisor powered by GenAI";

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <div className={cn("dark", "font-sans", "min-h-screen")}>
      <Providers>
        {children}
      </Providers>
    </div>
  );
}
