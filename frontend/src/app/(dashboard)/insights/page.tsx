
import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { api } from "@/lib/api";
import { Lightbulb, Navigation, CheckCircle, Trash2 } from "lucide-react";
import { useNavigate } from "react-router-dom";

export default function InsightsPage() {
  const queryClient = useQueryClient();
  const router = useNavigate();

  const { data: insights = [], isLoading } = useQuery({
    queryKey: ["insights"],
    queryFn: async () => {
      const res = await api.get("/insights");
      return res.data;
    },
  });

  const updateInsightMutation = useMutation({
    mutationFn: async ({ id, status }: { id: string; status: string }) => {
      await api.put(`/insights/${id}`, { status });
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["insights"] });
    },
  });

  const handleAction = (insight: any) => {
    updateInsightMutation.mutate({ id: insight.id, status: "COMPLETED" });
    if (insight.action_type === "navigate" && insight.action_payload) {
      try {
        const payload = JSON.parse(insight.action_payload);
        if (payload.endpoint) {
          router(payload.endpoint);
        } else if (payload.action === "view_document") {
          router(`/knowledge`); // Navigate to knowledge base
        }
      } catch (e) {
        console.error("Failed to parse action payload", e);
      }
    } else if (insight.action_type === "api_call") {
      // Just mark complete for now, could trigger an actual API call
      console.log("Triggered API call:", insight.action_payload);
    }
  };

  const handleDismiss = (id: string) => {
    updateInsightMutation.mutate({ id, status: "DISMISSED" });
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-end">
        <div>
          <h1 className="text-3xl font-bold mb-2 flex items-center gap-2">
            <Lightbulb className="w-8 h-8 text-yellow-500" />
            Insight Center
          </h1>
          <p className="text-slate-400">
            Actionable intelligence based on your profile, documents, and progress.
          </p>
        </div>
      </div>

      {isLoading ? (
        <div className="text-center py-12 text-slate-400">Loading insights...</div>
      ) : insights.length === 0 ? (
        <div className="text-center py-12 text-slate-400 bg-slate-900/50 rounded-xl border border-slate-800">
          <Lightbulb className="w-12 h-12 mx-auto mb-4 opacity-50" />
          <p>No new insights at the moment.</p>
          <p className="text-sm">Upload documents or update your profile to generate more.</p>
        </div>
      ) : (
        <div className="grid gap-4">
          {insights.map((insight: any) => (
            <div 
              key={insight.id} 
              className={`p-6 rounded-xl border bg-slate-900/50 flex flex-col md:flex-row justify-between items-start md:items-center gap-4 transition-all hover:bg-slate-800/50 ${
                insight.priority === 'HIGH' ? 'border-red-500/50' :
                insight.priority === 'MEDIUM' ? 'border-yellow-500/50' : 'border-indigo-500/50'
              }`}
            >
              <div className="flex-1">
                <div className="flex items-center gap-2 mb-1">
                  <span className={`text-xs font-semibold px-2 py-0.5 rounded-full ${
                    insight.priority === 'HIGH' ? 'bg-red-500/10 text-red-400' :
                    insight.priority === 'MEDIUM' ? 'bg-yellow-500/10 text-yellow-400' : 'bg-indigo-500/10 text-indigo-400'
                  }`}>
                    {insight.priority} PRIORITY
                  </span>
                  <span className="text-xs text-slate-500 bg-slate-800 px-2 py-0.5 rounded-full uppercase">
                    {insight.source_type}
                  </span>
                </div>
                <h3 className="text-xl font-medium text-white mb-1">{insight.title}</h3>
                <p className="text-slate-400">{insight.description}</p>
              </div>
              <div className="flex gap-2">
                <button
                  onClick={() => handleAction(insight)}
                  className="flex items-center gap-2 px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white rounded-lg transition-colors"
                >
                  {insight.action_type === 'navigate' ? <Navigation className="w-4 h-4" /> : <CheckCircle className="w-4 h-4" />}
                  Take Action
                </button>
                <button
                  onClick={() => handleDismiss(insight.id)}
                  className="p-2 text-slate-400 hover:text-white hover:bg-slate-700 rounded-lg transition-colors"
                  title="Dismiss"
                >
                  <Trash2 className="w-5 h-5" />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
