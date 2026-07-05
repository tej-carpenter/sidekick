
import { useEffect } from "react";
import { toast } from "react-hot-toast";
import { api } from "@/lib/api";

export function GlobalNotifications() {
  useEffect(() => {
    const fetchUnnotifiedInsights = async () => {
      try {
        const { data } = await api.get("/insights/unnotified");
        if (data && data.length > 0) {
          data.forEach((insight: any) => {
            toast.success(`New Insight: ${insight.title}\n\n${insight.description}`, {
              duration: 6000,
              icon: '💡',
            });
          });
        }
      } catch (e) {
        // Silently fail if unauthenticated or network error
      }
    };

    // Poll every 15 seconds
    const interval = setInterval(fetchUnnotifiedInsights, 15000);
    
    // Initial fetch
    fetchUnnotifiedInsights();

    return () => clearInterval(interval);
  }, []);

  return null;
}
