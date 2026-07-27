
import { createContext, useContext, useEffect, useState } from "react";
import { api } from "@/lib/api";
import { useNavigate, useLocation } from "react-router-dom";

interface User {
  id: string;
  email: string;
  name: string;
  department?: string;
  semester?: string;
  cgpa?: number;
  interests?: string;
  career_goal?: string;
  google_calendar_connected?: boolean;
}

interface AuthContextType {
  user: User | null;
  isLoading: boolean;
  login: (token: string) => void;
  logout: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const router = useNavigate();
  const pathname = useLocation().pathname;

  useEffect(() => {
    const fetchUser = async () => {
      const token = localStorage.getItem("token");
      if (!token) {
        setIsLoading(false);
        if (pathname !== "/login" && pathname !== "/signup") {
          router("/login");
        }
        return;
      }

      try {
        const { data } = await api.get<User>("/auth/me");
        setUser(data);
        if (pathname === "/login" || pathname === "/signup") {
          router("/dashboard");
        }
      } catch (error) {
        localStorage.removeItem("token");
        if (pathname !== "/login" && pathname !== "/signup") {
          router("/login");
        }
      } finally {
        setIsLoading(false);
      }
    };

    fetchUser();
  }, [pathname, router]);

  const login = (token: string) => {
    localStorage.setItem("token", token);
    router("/dashboard");
  };

  const logout = () => {
    localStorage.removeItem("token");
    setUser(null);
    router("/login");
  };

  return (
    <AuthContext.Provider value={{ user, isLoading, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return context;
};
