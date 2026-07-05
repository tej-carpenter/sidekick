

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { Link } from "react-router-dom";
import { useLocation } from "react-router-dom";
import { Map as MapIcon, ChevronRight, Clock, PlusCircle } from "lucide-react";

interface RoadmapSummary {
  id: string;
  title: string;
  progress_percentage: number;
  updated_at: string;
}

export function RoadmapSidebar() {
  const [roadmaps, setRoadmaps] = useState<RoadmapSummary[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const pathname = useLocation().pathname;

  useEffect(() => {
    fetchRoadmaps();
  }, [pathname]); // Refresh when navigating

  const fetchRoadmaps = async () => {
    try {
      const { data } = await api.get("/roadmaps");
      setRoadmaps(data);
    } catch (error) {
      console.error("Failed to fetch roadmaps", error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <aside className="w-80 border-l border-slate-800 bg-slate-900/50 flex flex-col h-full flex-shrink-0">
      <div className="h-20 flex items-center px-6 border-b border-slate-800 shrink-0">
        <h2 className="font-semibold text-lg flex items-center gap-2">
          <MapIcon className="w-5 h-5 text-indigo-400" />
          Roadmap Library
        </h2>
      </div>

      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {isLoading ? (
          <div className="text-center text-sm text-slate-500 py-4">Loading...</div>
        ) : roadmaps.length === 0 ? (
          <div className="text-center text-sm text-slate-500 py-8 px-4 bg-slate-900 rounded-xl border border-slate-800 border-dashed">
            No roadmaps yet. Ask Sidekick to generate one!
          </div>
        ) : (
          roadmaps.map((rm) => (
            <Link to={`/roadmaps/${rm.id}`}
              className={`block bg-slate-900 border ${
                pathname === `/roadmaps/${rm.id}` ? 'border-indigo-500/50 ring-1 ring-indigo-500/20' : 'border-slate-800'
              } rounded-xl p-4 hover:border-slate-700 transition-all hover:shadow-lg group`}
            >
              <h3 className="font-medium text-slate-200 text-sm truncate mb-3 group-hover:text-indigo-300 transition-colors">
                {rm.title}
              </h3>
              
              <div className="space-y-1.5">
                <div className="flex justify-between text-xs text-slate-400">
                  <span>Progress</span>
                  <span className="font-medium text-indigo-400">{rm.progress_percentage}%</span>
                </div>
                <div className="h-1.5 bg-slate-800 rounded-full overflow-hidden">
                  <div 
                    className="h-full bg-indigo-500 rounded-full transition-all duration-500 ease-out"
                    style={{ width: `${rm.progress_percentage}%` }}
                  />
                </div>
              </div>

              <div className="flex items-center justify-between mt-4 text-[10px] text-slate-500 font-medium uppercase tracking-wider">
                <div className="flex items-center gap-1">
                  <Clock className="w-3 h-3" />
                  {new Date(rm.updated_at).toLocaleDateString()}
                </div>
                <ChevronRight className="w-3 h-3 opacity-0 group-hover:opacity-100 transition-opacity" />
              </div>
            </Link>
          ))
        )}
      </div>
      
      <div className="p-4 border-t border-slate-800 shrink-0">
        <Link to="/sidekick"
          className="flex items-center justify-center gap-2 w-full py-2.5 bg-indigo-600/20 text-indigo-400 hover:bg-indigo-600/30 hover:text-indigo-300 rounded-lg text-sm font-medium transition-colors border border-indigo-500/20"
        >
          <PlusCircle className="w-4 h-4" />
          New Roadmap
        </Link>
      </div>
    </aside>
  );
}
