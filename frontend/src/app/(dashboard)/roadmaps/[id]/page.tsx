
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { api } from "@/lib/api";
import { useNavigate, useParams } from "react-router-dom";
import { Map as MapIcon, Calendar, CheckCircle2, Circle, ChevronDown, ChevronRight, Loader2, Trash2, Edit2, X, Check } from "lucide-react";
import { useState } from "react";

interface RoadmapTask {
  id: string;
  roadmap_id: string;
  parent_task_id: string | null;
  title: string;
  completed: boolean;
  order_index: number;
}

interface Roadmap {
  id: string;
  title: string;
  content: string;
  progress_percentage: number;
  created_at: string;
  updated_at: string;
  tasks: RoadmapTask[];
}

export default function RoadmapViewerPage() {
  const params = useParams();
  const id = params.id as string;
  const queryClient = useQueryClient();
  const router = useNavigate();
  const [expandedSections, setExpandedSections] = useState<Record<string, boolean>>({});
  const [isEditingTitle, setIsEditingTitle] = useState(false);
  const [newTitle, setNewTitle] = useState("");
  const [showDeleteModal, setShowDeleteModal] = useState(false);

  const { data: roadmap, isLoading } = useQuery({
    queryKey: ["roadmap", id],
    queryFn: async () => {
      const { data } = await api.get<Roadmap>(`/roadmaps/${id}`);
      return data;
    },
  });

  const toggleMutation = useMutation({
    mutationFn: async ({ taskId, completed }: { taskId: string, completed: boolean }) => {
      const { data } = await api.put(`/roadmaps/${id}/tasks/${taskId}`, { completed });
      return data;
    },
    onMutate: async ({ taskId, completed }) => {
      await queryClient.cancelQueries({ queryKey: ["roadmap", id] });
      const previousRoadmap = queryClient.getQueryData<Roadmap>(["roadmap", id]);
      
      if (previousRoadmap) {
        queryClient.setQueryData<Roadmap>(["roadmap", id], old => {
          if (!old) return old;
          
          const toggleTaskAndChildren = (tasks: RoadmapTask[], targetId: string, status: boolean): RoadmapTask[] => {
            let newTasks = [...tasks];
            const targetTask = newTasks.find(t => t.id === targetId);
            if (targetTask) {
              targetTask.completed = status;
              const children = newTasks.filter(t => t.parent_task_id === targetId);
              for (const child of children) {
                newTasks = toggleTaskAndChildren(newTasks, child.id, status);
              }
            }
            return newTasks;
          };
          
          return {
            ...old,
            tasks: toggleTaskAndChildren(old.tasks, taskId, completed)
          };
        });
      }
      return { previousRoadmap };
    },
    onError: (err, newTodo, context) => {
      if (context?.previousRoadmap) {
        queryClient.setQueryData(["roadmap", id], context.previousRoadmap);
      }
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ["roadmap", id] });
      queryClient.invalidateQueries({ queryKey: ["roadmaps"] }); // update sidebar
    }
  });

  const deleteMutation = useMutation({
    mutationFn: async () => {
      await api.delete(`/roadmaps/${id}`);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["roadmaps"] });
      router('/roadmaps');
    }
  });

  const renameMutation = useMutation({
    mutationFn: async (title: string) => {
      const { data } = await api.put(`/roadmaps/${id}/rename`, { title });
      return data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["roadmap", id] });
      queryClient.invalidateQueries({ queryKey: ["roadmaps"] });
      setIsEditingTitle(false);
    }
  });

  const handleRenameSubmit = () => {
    if (newTitle.trim() && newTitle !== roadmap?.title) {
      renameMutation.mutate(newTitle.trim());
    } else {
      setIsEditingTitle(false);
    }
  };

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-full">
        <Loader2 className="w-8 h-8 text-indigo-500 animate-spin" />
      </div>
    );
  }

  if (!roadmap) {
    return <div className="text-center text-slate-400 mt-10">Roadmap not found.</div>;
  }

  const toggleExpand = (taskId: string) => {
    setExpandedSections(prev => ({
      ...prev,
      [taskId]: prev[taskId] === undefined ? false : !prev[taskId]
    }));
  };

  const handleToggleTask = (taskId: string, currentStatus: boolean, e: React.MouseEvent) => {
    e.stopPropagation();
    toggleMutation.mutate({ taskId, completed: !currentStatus });
  };

  // Build tree
  const rootTasks = roadmap.tasks.filter(t => !t.parent_task_id).sort((a, b) => a.order_index - b.order_index);
  
  const getChildren = (parentId: string) => {
    return roadmap.tasks.filter(t => t.parent_task_id === parentId).sort((a, b) => a.order_index - b.order_index);
  };

  return (
    <div className="max-w-4xl mx-auto space-y-8 pb-20">
      {/* Header */}
      <div className="bg-slate-900 border border-slate-800 rounded-3xl p-8 relative overflow-hidden shadow-xl">
        <div className="absolute top-0 right-0 w-64 h-64 bg-indigo-500/10 rounded-full blur-3xl -translate-y-1/2 translate-x-1/3 pointer-events-none"></div>
        <div className="relative z-10 flex flex-col md:flex-row md:items-start justify-between gap-6">
          <div className="flex-1">
            <div className="flex items-start justify-between gap-4 mb-4">
              <div className="flex items-center gap-3 flex-1">
                <div className="bg-indigo-500/20 p-2.5 rounded-xl shrink-0 mt-1">
                  <MapIcon className="w-6 h-6 text-indigo-400" />
                </div>
                {isEditingTitle ? (
                  <div className="flex items-center gap-2 flex-1">
                    <input 
                      type="text" 
                      value={newTitle}
                      onChange={e => setNewTitle(e.target.value)}
                      onKeyDown={e => e.key === 'Enter' && handleRenameSubmit()}
                      autoFocus
                      className="bg-slate-950 border border-indigo-500/50 rounded-lg px-3 py-1.5 text-2xl font-bold text-white w-full max-w-md focus:outline-none focus:ring-2 focus:ring-indigo-500/50"
                    />
                    <button onClick={handleRenameSubmit} disabled={renameMutation.isPending} className="p-2 bg-emerald-500/20 text-emerald-400 rounded-lg hover:bg-emerald-500/30">
                      <Check className="w-5 h-5" />
                    </button>
                    <button onClick={() => setIsEditingTitle(false)} className="p-2 bg-slate-800 text-slate-400 rounded-lg hover:bg-slate-700">
                      <X className="w-5 h-5" />
                    </button>
                  </div>
                ) : (
                  <div className="flex items-center gap-3">
                    <h1 className="text-3xl font-bold text-white">{roadmap.title}</h1>
                    <button 
                      onClick={() => {
                        setNewTitle(roadmap.title);
                        setIsEditingTitle(true);
                      }}
                      className="p-1.5 text-slate-500 hover:text-indigo-400 hover:bg-indigo-500/10 rounded-lg transition-colors mt-1"
                    >
                      <Edit2 className="w-4 h-4" />
                    </button>
                  </div>
                )}
              </div>
            </div>
            
            <div className="flex items-center gap-4 text-sm text-slate-400 font-medium ml-14">
              <span className="flex items-center gap-1.5">
                <Calendar className="w-4 h-4" />
                Created {new Date(roadmap.created_at).toLocaleDateString()}
              </span>
              <span className="flex items-center gap-1.5">
                <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                {roadmap.tasks.filter(t => t.completed && getChildren(t.id).length === 0).length} / {roadmap.tasks.filter(t => getChildren(t.id).length === 0).length} Tasks
              </span>
            </div>
          </div>
          
          <div className="flex items-start gap-4">
            <div className="bg-slate-950 border border-slate-800 p-4 rounded-2xl flex flex-col items-center justify-center min-w-[140px] shrink-0">
              <div className="text-3xl font-bold text-indigo-400 mb-1">{roadmap.progress_percentage}%</div>
              <div className="text-xs text-slate-500 uppercase tracking-wider font-semibold">Completed</div>
            </div>
            <button 
              onClick={() => setShowDeleteModal(true)}
              className="p-3 bg-red-500/10 text-red-400 hover:bg-red-500/20 rounded-xl transition-colors border border-red-500/20"
              title="Delete Roadmap"
            >
              <Trash2 className="w-5 h-5" />
            </button>
          </div>
        </div>
      </div>

      {/* Interactive Checklist Tree */}
      <div className="space-y-6">
        {rootTasks.map(phase => {
          const isPhaseExpanded = expandedSections[phase.id] !== false; // Default true
          const topics = getChildren(phase.id);
          
          return (
            <div key={phase.id} className="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-lg transition-all">
              {/* Phase Header */}
              <div 
                className={`p-5 flex items-center justify-between cursor-pointer hover:bg-slate-800/50 transition-colors ${phase.completed ? 'bg-emerald-950/20' : ''}`}
                onClick={() => toggleExpand(phase.id)}
              >
                <div className="flex items-center gap-4">
                  <button 
                    onClick={(e) => handleToggleTask(phase.id, phase.completed, e)}
                    className="shrink-0 hover:scale-110 transition-transform"
                  >
                    {phase.completed ? (
                      <CheckCircle2 className="w-6 h-6 text-emerald-500" />
                    ) : (
                      <Circle className="w-6 h-6 text-slate-600 hover:text-indigo-400" />
                    )}
                  </button>
                  <h2 className={`text-xl font-bold ${phase.completed ? 'text-slate-400 line-through' : 'text-slate-100'}`}>
                    {phase.title}
                  </h2>
                </div>
                <div className="text-slate-500">
                  {isPhaseExpanded ? <ChevronDown className="w-5 h-5" /> : <ChevronRight className="w-5 h-5" />}
                </div>
              </div>

              {/* Topics & Tasks */}
              {isPhaseExpanded && (
                <div className="p-5 pt-0 space-y-6 border-t border-slate-800/50 mt-2">
                  {topics.map(topic => {
                    const tasks = getChildren(topic.id);
                    return (
                      <div key={topic.id} className="pl-6 border-l-2 border-slate-800 space-y-3">
                        <div className="flex items-center gap-3">
                          <h3 className={`text-lg font-semibold ${topic.completed ? 'text-slate-500 line-through' : 'text-indigo-300'}`}>
                            {topic.title}
                          </h3>
                        </div>
                        
                        <div className="space-y-2 pl-4">
                          {tasks.map(task => (
                            <div 
                              key={task.id} 
                              className={`flex items-start gap-3 p-3 rounded-xl transition-all cursor-pointer border ${
                                task.completed 
                                  ? 'bg-emerald-500/5 border-emerald-500/20' 
                                  : 'bg-slate-950/50 border-slate-800/50 hover:border-indigo-500/30 hover:bg-slate-800/50'
                              }`}
                              onClick={(e) => handleToggleTask(task.id, task.completed, e)}
                            >
                              <div className="shrink-0 mt-0.5">
                                {task.completed ? (
                                  <CheckCircle2 className="w-5 h-5 text-emerald-500" />
                                ) : (
                                  <Circle className="w-5 h-5 text-slate-600" />
                                )}
                              </div>
                              <span className={`text-base font-medium ${task.completed ? 'text-slate-500 line-through' : 'text-slate-300'}`}>
                                {task.title}
                              </span>
                            </div>
                          ))}
                        </div>
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          );
        })}
      </div>

      {/* Delete Modal */}
      {showDeleteModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm p-4">
          <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 max-w-sm w-full shadow-2xl relative">
            <button 
              onClick={() => setShowDeleteModal(false)}
              className="absolute top-4 right-4 text-slate-500 hover:text-slate-300 transition-colors"
            >
              <X className="w-5 h-5" />
            </button>
            <div className="w-12 h-12 bg-red-500/20 rounded-full flex items-center justify-center mb-4 mx-auto">
              <Trash2 className="w-6 h-6 text-red-400" />
            </div>
            <h3 className="text-xl font-bold text-center mb-2">Delete Roadmap?</h3>
            <p className="text-slate-400 text-sm text-center mb-6">
              This action cannot be undone. It will permanently remove "{roadmap.title}" and all its tasks.
            </p>
            <div className="flex gap-3">
              <button 
                onClick={() => setShowDeleteModal(false)}
                className="flex-1 px-4 py-2 bg-slate-800 hover:bg-slate-700 text-white rounded-xl font-medium transition-colors"
                disabled={deleteMutation.isPending}
              >
                Cancel
              </button>
              <button 
                onClick={() => deleteMutation.mutate()}
                className="flex-1 px-4 py-2 bg-red-500 hover:bg-red-600 text-white rounded-xl font-medium transition-colors flex justify-center items-center"
                disabled={deleteMutation.isPending}
              >
                {deleteMutation.isPending ? <Loader2 className="w-4 h-4 animate-spin" /> : "Delete"}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
