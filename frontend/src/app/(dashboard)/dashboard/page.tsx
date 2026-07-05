

import { useAuth } from "@/components/auth-provider";
import { Link } from "react-router-dom";
import { useNavigate } from "react-router-dom";
import { ArrowRight, BookOpen, Map as MapIcon, Calendar, CheckCircle, Bell, Clock, AlertTriangle, Lightbulb } from "lucide-react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { api } from "@/lib/api";

export default function DashboardPage() {
  const { user } = useAuth();
  
  if (!user) return null;

  return (
    <div className="space-y-6">
      {/* Top Section: Insights & Profile */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Insights Widget */}
        <div className="lg:col-span-2">
          <InsightsWidget />
        </div>
        
        {/* Profile Summary */}
        <div className="bg-slate-900 border border-slate-800 rounded-3xl p-6 relative overflow-hidden">
          <div className="absolute top-0 right-0 w-32 h-32 bg-indigo-500/10 rounded-full blur-3xl -translate-y-1/2 translate-x-1/2"></div>
          <div className="relative z-10">
            <h3 className="text-xl font-bold mb-4">Profile</h3>
            <div className="space-y-4">
              <div className="flex justify-between items-center border-b border-slate-800/50 pb-2">
                <span className="text-slate-400 text-sm">Department</span>
                <span className="font-medium text-sm text-right max-w-[120px] truncate" title={user.department}>{user.department || '-'}</span>
              </div>
              <div className="flex justify-between items-center border-b border-slate-800/50 pb-2">
                <span className="text-slate-400 text-sm">Semester</span>
                <span className="font-medium text-sm">{user.semester || '-'}</span>
              </div>
              <div className="flex justify-between items-center border-b border-slate-800/50 pb-2">
                <span className="text-slate-400 text-sm">CGPA</span>
                <span className="font-medium text-sm">{user.cgpa || '-'}</span>
              </div>
              <div className="pt-2">
                <Link to="/profile" className="text-indigo-400 hover:text-indigo-300 text-sm font-medium inline-flex items-center">
                  Edit Profile <ArrowRight className="w-4 h-4 ml-1" />
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Middle Section: Roadmaps & Planner */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <RoadmapWidget />
        <SidekickWidget />
      </div>

      {/* Bottom Section: Recent Knowledge */}
      <div>
        <KnowledgeWidget />
      </div>
    </div>
  );
}

function InsightsWidget() {
  const queryClient = useQueryClient();
  const router = useNavigate();
  const { data: insights, isLoading } = useQuery({
    queryKey: ["insights"],
    queryFn: async () => {
      const { data } = await api.get<any[]>("/insights");
      return data;
    },
  });

  const dismissMutation = useMutation({
    mutationFn: async (id: string) => {
      return api.put(`/insights/${id}`, { status: "DISMISSED" });
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["insights"] });
    }
  });

  const actionMutation = useMutation({
    mutationFn: async ({ id, actionData }: { id: string, actionData: any }) => {
      const action = actionData.action;
      if (action === "generate_roadmap") {
        await api.post("/roadmaps/generate", { title: `${actionData.topic} Roadmap` });
      } else if (action === "generate_roadmaps") {
         for(const subject of actionData.subjects) {
             await api.post("/roadmaps/generate", { title: `${subject} Roadmap` });
         }
      }
      return api.put(`/insights/${id}`, { status: "COMPLETED" });
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["insights"] });
      queryClient.invalidateQueries({ queryKey: ["roadmaps"] });
    }
  });

  if (isLoading) {
    return (
      <div className="bg-slate-900 border border-slate-800 rounded-3xl p-6 min-h-[250px] flex items-center justify-center">
        <div className="w-8 h-8 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin"></div>
      </div>
    );
  }

  if (!insights || insights.length === 0) {
    return (
      <div className="bg-slate-900 border border-slate-800 rounded-3xl p-6 min-h-[250px] flex flex-col items-center justify-center text-center">
        <div className="w-12 h-12 bg-slate-800 rounded-2xl flex items-center justify-center mb-3">
          <CheckCircle className="w-6 h-6 text-emerald-400" />
        </div>
        <h3 className="text-lg font-bold mb-1">You're all caught up!</h3>
        <p className="text-slate-400 text-sm max-w-sm">
          No active insights right now. Upload documents or update your profile to generate new insights.
        </p>
      </div>
    );
  }

  const getPriorityColor = (priority: string) => {
    switch(priority) {
      case "HIGH": return "text-red-400 bg-red-400/10 border-red-400/20";
      case "MEDIUM": return "text-amber-400 bg-amber-400/10 border-amber-400/20";
      case "LOW": return "text-emerald-400 bg-emerald-400/10 border-emerald-400/20";
      default: return "text-slate-400 bg-slate-400/10 border-slate-400/20";
    }
  };

  const getPriorityIcon = (priority: string) => {
    switch(priority) {
      case "HIGH": return <AlertTriangle className="w-4 h-4" />;
      case "MEDIUM": return <Clock className="w-4 h-4" />;
      case "LOW": return <Bell className="w-4 h-4" />;
      default: return <Bell className="w-4 h-4" />;
    }
  }

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-3xl p-6 h-full flex flex-col">
      <div className="flex items-center gap-2 mb-6">
        <div className="w-8 h-8 bg-indigo-500/20 rounded-xl flex items-center justify-center">
          <Lightbulb className="w-4 h-4 text-indigo-400" />
        </div>
        <h3 className="text-xl font-bold">Actionable Insights</h3>
      </div>
      
      <div className="space-y-4 flex-1 overflow-y-auto pr-2">
        {insights.map((insight) => {
          let actionData = null;
          if (insight.action_payload) {
             try { actionData = JSON.parse(insight.action_payload); } catch(e){}
          }

          return (
            <div key={insight.id} className="bg-slate-950 border border-slate-800/50 rounded-2xl p-4 transition-all hover:border-slate-700">
              <div className="flex gap-4">
                <div className={`mt-1 flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center border ${getPriorityColor(insight.priority)}`}>
                  {getPriorityIcon(insight.priority)}
                </div>
                <div className="flex-1">
                  <h4 className="font-semibold text-slate-200 mb-1">{insight.title}</h4>
                  <p className="text-sm text-slate-400 mb-4">{insight.description}</p>
                  
                  <div className="flex items-center gap-2">
                    {actionData && (
                      <button 
                        onClick={() => {
                           if(actionData.action === "view_document" || actionData.endpoint === "/knowledge") {
                               router(`/knowledge`);
                           } else if(actionData.action === "view_profile" || actionData.endpoint === "/profile") {
                               router(`/profile`);
                           } else if(actionData.endpoint) {
                               router(actionData.endpoint);
                           } else {
                               actionMutation.mutate({ id: insight.id, actionData });
                           }
                        }}
                        disabled={actionMutation.isPending}
                        className="bg-indigo-500 hover:bg-indigo-600 text-white text-xs font-medium px-3 py-1.5 rounded-lg transition-colors"
                      >
                        {actionData.action === "generate_roadmap" || actionData.action === "generate_roadmaps" ? "Take Action" : "View"}
                      </button>
                    )}
                    <button 
                      onClick={() => dismissMutation.mutate(insight.id)}
                      disabled={dismissMutation.isPending}
                      className="text-slate-400 hover:text-white hover:bg-slate-800 text-xs font-medium px-3 py-1.5 rounded-lg transition-colors"
                    >
                      Dismiss
                    </button>
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}

function RoadmapWidget() {
  const { data: roadmaps, isLoading } = useQuery({
    queryKey: ["roadmaps"],
    queryFn: async () => {
      const { data } = await api.get<any[]>("/roadmaps");
      return data;
    },
  });

  if (isLoading) {
    return (
      <div className="bg-slate-900 border border-slate-800 rounded-3xl p-6 min-h-[250px] flex items-center justify-center">
        <div className="w-8 h-8 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin"></div>
      </div>
    );
  }

  const activeRoadmap = roadmaps && roadmaps.length > 0 ? roadmaps[0] : null;

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-3xl p-6 flex flex-col">
      <div className="flex justify-between items-center mb-6">
        <h3 className="text-lg font-bold flex items-center gap-2">
          <MapIcon className="w-5 h-5 text-emerald-400" />
          Active Roadmap
        </h3>
        <Link to="/roadmaps" className="text-sm font-medium text-slate-400 hover:text-white">View All</Link>
      </div>

      {activeRoadmap ? (
        <div className="bg-slate-950 border border-slate-800 rounded-2xl p-5 flex-1 flex flex-col justify-between">
          <div>
             <h4 className="font-semibold text-slate-200 mb-2 truncate" title={activeRoadmap.title}>{activeRoadmap.title}</h4>
             <div className="w-full bg-slate-800 rounded-full h-2 mb-2">
               <div className="bg-emerald-500 h-2 rounded-full" style={{ width: `${activeRoadmap.progress_percentage}%` }}></div>
             </div>
             <p className="text-xs text-slate-400 text-right">{activeRoadmap.progress_percentage}% Complete</p>
          </div>
          <Link to={`/roadmaps/${activeRoadmap.id}`} className="mt-4 w-full block text-center bg-emerald-500/10 text-emerald-400 hover:bg-emerald-500/20 py-2 rounded-xl text-sm font-medium transition-colors">
            Continue Roadmap
          </Link>
        </div>
      ) : (
        <div className="bg-slate-950 border border-slate-800 rounded-2xl p-5 flex-1 flex flex-col items-center justify-center text-center">
          <p className="text-slate-400 text-sm mb-4">No active roadmaps.</p>
          <Link to="/roadmaps" className="bg-slate-800 text-white hover:bg-slate-700 py-2 px-4 rounded-xl text-sm font-medium transition-colors">
            Create One
          </Link>
        </div>
      )}
    </div>
  );
}

function SidekickWidget() {
  return (
    <div className="bg-slate-900 border border-slate-800 rounded-3xl p-6 flex flex-col">
      <div className="flex justify-between items-center mb-6">
        <h3 className="text-lg font-bold flex items-center gap-2">
          <Calendar className="w-5 h-5 text-amber-400" />
          Upcoming Events
        </h3>
        <Link to="/sidekick" className="text-sm font-medium text-slate-400 hover:text-white">Chat with Sidekick</Link>
      </div>
      <div className="bg-slate-950 border border-slate-800 rounded-2xl p-5 flex-1 flex items-center justify-center text-center">
         <p className="text-slate-400 text-sm">No upcoming events scheduled.</p>
      </div>
    </div>
  );
}

function KnowledgeWidget() {
  const { data: documents, isLoading } = useQuery({
    queryKey: ["documents"],
    queryFn: async () => {
      const { data } = await api.get<any[]>("/documents");
      return data;
    },
  });

  if (isLoading) {
    return <div className="h-32 bg-slate-900 rounded-3xl animate-pulse"></div>;
  }

  const recentDocs = documents ? documents.slice(0, 3) : [];

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-3xl p-6">
      <div className="flex justify-between items-center mb-6">
        <h3 className="text-lg font-bold flex items-center gap-2">
          <BookOpen className="w-5 h-5 text-indigo-400" />
          Recent Knowledge
        </h3>
        <Link to="/knowledge" className="text-sm font-medium text-slate-400 hover:text-white">View Library</Link>
      </div>

      {recentDocs.length > 0 ? (
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
          {recentDocs.map(doc => (
            <div key={doc.id} className="bg-slate-950 border border-slate-800 rounded-2xl p-4 flex flex-col">
              <h4 className="font-semibold text-sm truncate mb-2" title={doc.filename}>{doc.filename}</h4>
              <span className="text-xs text-indigo-400 bg-indigo-500/10 px-2 py-1 rounded-md self-start">{doc.classification || 'Document'}</span>
            </div>
          ))}
        </div>
      ) : (
        <div className="bg-slate-950 border border-slate-800 rounded-2xl p-6 text-center">
          <p className="text-slate-400 text-sm">No documents found. Upload materials to build your knowledge base.</p>
        </div>
      )}
    </div>
  );
}
