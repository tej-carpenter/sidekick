

import { Map as MapIcon } from "lucide-react";
import { Link } from "react-router-dom";

export default function RoadmapsLandingPage() {
  return (
    <div className="flex flex-col items-center justify-center h-full min-h-[60vh] text-center space-y-6">
      <div className="bg-slate-900 border border-slate-800 rounded-full p-6 shadow-2xl">
        <MapIcon className="w-16 h-16 text-indigo-500" />
      </div>
      <div className="space-y-2">
        <h1 className="text-3xl font-bold text-white">Roadmap Library</h1>
        <p className="text-slate-400 max-w-md mx-auto">
          Select a roadmap from the sidebar to track your progress, or generate a new one using the Advisor.
        </p>
      </div>
      <Link to="/sidekick"
        className="px-6 py-3 bg-indigo-600 hover:bg-indigo-500 text-white font-medium rounded-xl transition-all shadow-[0_0_15px_rgba(99,102,241,0.3)] hover:shadow-[0_0_25px_rgba(99,102,241,0.5)]"
      >
        Go to Sidekick
      </Link>
    </div>
  );
}
