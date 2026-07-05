

import { useAuth } from "@/components/auth-provider";
import { Toaster } from 'react-hot-toast';
import { Link } from "react-router-dom";
import { useLocation } from "react-router-dom";
import { 
  LayoutDashboard, 
  UserCircle, 
  FileText, 
  MessageSquare, 
  Lightbulb, 
  Map as MapIcon, 
  LogOut,
  GraduationCap
} from "lucide-react";
import { RoadmapSidebar } from "@/components/RoadmapSidebar";
import { GlobalNotifications } from "@/components/GlobalNotifications";
import { Calendar } from "lucide-react";
import { Outlet } from "react-router-dom";

export default function DashboardLayout() {
  const { user, logout, isLoading } = useAuth();
  const pathname = useLocation().pathname;

  if (isLoading) {
    return <div className="min-h-screen bg-slate-950 flex items-center justify-center text-white">Loading...</div>;
  }

  if (!user) {
    return null; // Will redirect in AuthProvider
  }

  const navItems = [
    { name: "Dashboard", href: "/dashboard", icon: LayoutDashboard },
    { name: "Documents", href: "/knowledge", icon: FileText },
    { name: "Sidekick", href: "/sidekick", icon: MessageSquare },
    { name: "Roadmaps", href: "/roadmaps", icon: MapIcon },
    { name: "Events", href: "/events", icon: Calendar },
    { name: "Insights", href: "/insights", icon: Lightbulb },
    { name: "Profile", href: "/profile", icon: UserCircle },
  ];


  return (
    <div className="flex h-screen bg-slate-950 text-white selection:bg-indigo-500/30 overflow-hidden">
      <GlobalNotifications />
      <Toaster position="top-right" toastOptions={{
        style: {
          background: '#1e293b',
          color: '#fff',
          border: '1px solid #334155'
        }
      }} />
      {/* Sidebar */}
      <aside className="w-64 border-r border-slate-800 bg-slate-900/50 flex flex-col h-full flex-shrink-0">
        <div className="h-20 flex items-center px-6 border-b border-slate-800">
          <Link to="/dashboard" className="flex items-center gap-2 font-bold text-xl">
            <GraduationCap className="h-6 w-6 text-indigo-500" />
            <span>Sidekick</span>
          </Link>
        </div>

        <div className="p-4 flex-1 overflow-y-auto">
          <nav className="space-y-1">
            {navItems.map((item) => {
              const Icon = item.icon;
              const isActive = pathname === item.href;
              return (
                <Link 
                  key={item.name}
                  to={item.href}
                  className={`flex items-center gap-3 px-3 py-2.5 rounded-xl transition-colors ${
                    isActive
                      ? "bg-indigo-500/10 text-indigo-400 font-medium"
                      : "text-slate-400 hover:bg-slate-800/50 hover:text-slate-200"
                  }`}
                >
                  <Icon className="w-5 h-5" />
                  {item.name}
                </Link>
              );
            })}
          </nav>
        </div>

        <div className="p-4 border-t border-slate-800">
          <div className="mb-4 px-3">
            <p className="text-sm font-medium text-white truncate">{user.name}</p>
            <p className="text-xs text-slate-500 truncate">{user.email}</p>
          </div>
          <button
            onClick={logout}
            className="w-full flex items-center gap-3 px-3 py-2 text-red-400 hover:bg-red-500/10 rounded-xl transition-colors text-sm font-medium"
          >
            <LogOut className="w-4 h-4" />
            Sign Out
          </button>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 flex flex-col h-full overflow-hidden bg-slate-950">
        <header className="h-20 border-b border-slate-800 flex items-center px-8 shrink-0">
          <h1 className="text-xl font-semibold capitalize">
            {pathname.split("/").pop() || "Dashboard"}
          </h1>
        </header>
        <div className="flex-1 overflow-y-auto p-8">
          <div className="max-w-6xl mx-auto h-full">
            <Outlet />
          </div>
        </div>
      </main>

      {/* Secondary Right-Hand Sidebar for Roadmaps */}
      {pathname.startsWith("/roadmaps") || pathname === "/dashboard" ? (
        <RoadmapSidebar />
      ) : null}
    </div>
  );
}
