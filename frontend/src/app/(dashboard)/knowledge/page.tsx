
import { useState, useRef } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "@/lib/api";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { FileText, Upload, Trash2, Loader2, AlertCircle, CheckCircle, X } from "lucide-react";

interface Document {
  id: string;
  filename: string;
  file_type: string;
  classification: string;
  created_at: string;
}

export default function KnowledgePage() {
  const [file, setFile] = useState<File | null>(null);
  const [error, setError] = useState("");
  const [docToDelete, setDocToDelete] = useState<Document | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const queryClient = useQueryClient();
  const router = useNavigate();

  const { data: documents, isLoading } = useQuery({
    queryKey: ["documents"],
    queryFn: async () => {
      const { data } = await api.get<Document[]>("/documents");
      return data;
    },
  });

  const uploadMutation = useMutation({
    mutationFn: async (uploadFile: File) => {
      const formData = new FormData();
      formData.append("file", uploadFile);
      const { data } = await api.post("/documents/upload", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      return data;
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["documents"] });
      queryClient.invalidateQueries({ queryKey: ["insights"] }); // Upload triggers insights
      setFile(null);
      if (fileInputRef.current) fileInputRef.current.value = "";
    },
    onError: (err: any) => {
      setError(err.response?.data?.detail || "Failed to upload document");
    },
  });

  const deleteMutation = useMutation({
    mutationFn: async (id: string) => {
      await api.delete(`/documents/${id}`);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["documents"] });
      queryClient.invalidateQueries({ queryKey: ["insights"] }); // Deleting removes related insights
      setDocToDelete(null);
    },
  });

  const handleUpload = (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) return;
    setError("");
    uploadMutation.mutate(file);
  };

  const confirmDelete = () => {
    if (docToDelete) {
      deleteMutation.mutate(docToDelete.id);
    }
  };

  return (
    <div className="space-y-8">
      {/* Upload Section */}
      <div className="bg-slate-900 border border-slate-800 rounded-3xl p-8">
        <h2 className="text-xl font-bold mb-2">Upload to Knowledge Base</h2>
        <p className="text-slate-400 mb-6 text-sm">Upload syllabi, exam schedules, or notices. Our engine will classify them and generate proactive insights.</p>

        {error && (
          <div className="bg-red-500/10 border border-red-500/20 text-red-400 p-3 rounded-lg mb-6 text-sm flex items-center">
            <AlertCircle className="w-4 h-4 mr-2" />
            {error}
          </div>
        )}

        <form onSubmit={handleUpload} className="flex flex-col sm:flex-row gap-4 items-start sm:items-center">
          <div className="flex-1 relative w-full">
            <input
              type="file"
              ref={fileInputRef}
              accept=".pdf,.docx,.pptx"
              onChange={(e) => setFile(e.target.files?.[0] || null)}
              className="hidden"
              id="file-upload"
            />
            <label
              htmlFor="file-upload"
              className="w-full flex items-center justify-between bg-slate-950 border border-slate-700/50 hover:border-indigo-500/50 rounded-xl px-4 py-3 text-slate-300 cursor-pointer transition-colors"
            >
              <span className="truncate">{file ? file.name : "Choose a file..."}</span>
              <Upload className="w-5 h-5 text-slate-500" />
            </label>
          </div>
          <button
            type="submit"
            disabled={!file || uploadMutation.isPending}
            className="bg-indigo-600 hover:bg-indigo-500 text-white font-medium py-3 px-8 rounded-xl transition-all shadow-[0_0_15px_rgba(79,70,229,0.2)] disabled:opacity-50 disabled:cursor-not-allowed flex items-center w-full sm:w-auto justify-center"
          >
            {uploadMutation.isPending ? <Loader2 className="w-5 h-5 animate-spin mr-2" /> : null}
            Upload Document
          </button>
        </form>
      </div>

      {/* Documents List */}
      <div>
        <h3 className="text-lg font-semibold mb-4">Knowledge Library</h3>
        
        {isLoading ? (
          <div className="flex justify-center p-8">
            <Loader2 className="w-8 h-8 text-indigo-500 animate-spin" />
          </div>
        ) : documents && documents.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {documents.map((doc) => (
              <div key={doc.id} className="bg-slate-900 border border-slate-800 p-5 rounded-2xl flex flex-col group transition-all hover:border-indigo-500/50">
                <div className="flex justify-between items-start mb-4">
                  <div className="bg-slate-800/80 p-3 rounded-xl cursor-pointer hover:bg-indigo-500/20 transition-colors" onClick={() => router(`/knowledge/${doc.id}`)}>
                    <FileText className="w-6 h-6 text-indigo-400 group-hover:text-indigo-300" />
                  </div>
                  <div className="flex gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
                    <button
                      onClick={() => router(`/knowledge/${doc.id}`)}
                      className="text-indigo-400 hover:text-indigo-300 p-2 text-sm font-medium transition-colors"
                    >
                      Open
                    </button>
                    <button
                      onClick={() => setDocToDelete(doc)}
                      className="text-slate-500 hover:text-red-400 p-2 transition-colors disabled:opacity-50"
                      title="Delete document"
                    >
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </div>
                </div>
                <h4 
                  className="font-medium text-white truncate mb-1 cursor-pointer hover:text-indigo-300" 
                  title={doc.filename}
                  onClick={() => router(`/knowledge/${doc.id}`)}
                >
                  {doc.filename}
                </h4>
                <div className="flex justify-between text-xs text-slate-500 mt-auto pt-2 border-t border-slate-800/50">
                  <div className="flex flex-col gap-1">
                     <span className="uppercase font-medium text-slate-400">{doc.file_type}</span>
                     <span className="text-indigo-400 bg-indigo-500/10 px-1.5 py-0.5 rounded inline-block w-fit">{doc.classification || 'Unknown'}</span>
                  </div>
                  <span className="self-end">{new Date(doc.created_at).toLocaleDateString()}</span>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="text-center bg-slate-900/50 border border-slate-800 border-dashed rounded-3xl p-12">
            <div className="bg-slate-800 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
              <FileText className="w-8 h-8 text-slate-500" />
            </div>
            <h4 className="text-lg font-medium text-white mb-2">Knowledge base is empty</h4>
            <p className="text-slate-400">Upload your first document above to get started.</p>
          </div>
        )}
      </div>

      {/* Safe Deletion Modal */}
      {docToDelete && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm p-4">
          <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 max-w-sm w-full shadow-2xl relative">
            <button 
              onClick={() => setDocToDelete(null)}
              className="absolute top-4 right-4 text-slate-500 hover:text-slate-300 transition-colors"
            >
              <X className="w-5 h-5" />
            </button>
            <div className="w-12 h-12 bg-red-500/20 rounded-full flex items-center justify-center mb-4 mx-auto">
              <Trash2 className="w-6 h-6 text-red-400" />
            </div>
            <h3 className="text-xl font-bold text-center mb-2">Delete "{docToDelete.filename}"?</h3>
            <p className="text-slate-400 text-sm text-center mb-6">
              This action cannot be undone. It will permanently remove the document, its contents, and any associated generated insights.
            </p>
            <div className="flex gap-3">
              <button 
                onClick={() => setDocToDelete(null)}
                className="flex-1 px-4 py-2 bg-slate-800 hover:bg-slate-700 text-white rounded-xl font-medium transition-colors"
                disabled={deleteMutation.isPending}
              >
                Cancel
              </button>
              <button 
                onClick={confirmDelete}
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
