

import { useState, useRef, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "@/lib/api";
import { Send, User, Bot, Quote } from "lucide-react";
import toast from "react-hot-toast";
import { MarkdownRenderer } from "@/components/MarkdownRenderer";
import axios from "axios";

interface Citation {
  source: string;
  page: string;
  text_snippet: string;
}

interface Message {
  role: "user" | "assistant";
  content: string;
  citations?: Citation[];
}

export default function SidekickPage() {
  const router = useNavigate();
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [messages, setMessages] = useState<Message[]>([
    {
      role: "assistant",
      content: "Hello! I'm Sidekick, your AI assistant. I can answer questions based on your profile and uploaded documents. What would you like to know?"
    }
  ]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Optionally load chat history on mount
  useEffect(() => {
    const loadSessions = async () => {
      try {
        const { data: sessions } = await api.get("/sidekick/chat/sessions");
        if (sessions && sessions.length > 0) {
          const mostRecentSessionId = sessions[0].id;
          setSessionId(mostRecentSessionId);
          const { data: pastMessages } = await api.get(`/sidekick/chat/sessions/${mostRecentSessionId}`);
          if (pastMessages && pastMessages.length > 0) {
            setMessages(pastMessages.map((m: any) => ({
              role: m.role,
              content: m.content
            })));
          }
        }
      } catch (e) {
        console.error("Failed to load sessions", e);
      }
    };
    loadSessions();
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const userMsg: Message = { role: "user", content: input };
    const newMessages = [...messages, userMsg];
    
    setMessages(newMessages);
    setInput("");
    setIsLoading(true);

    try {
      const { data } = await api.post("/sidekick/chat", {
        messages: newMessages.map(m => ({ role: m.role, content: m.content })),
        session_id: sessionId
      });

      if (data.session_id) {
        setSessionId(data.session_id);
      }

      if (data.type === "roadmap_redirect" && data.roadmap_id) {
        toast.success("Roadmap saved to your library!");
        router(`/roadmaps/${data.roadmap_id}`);
        return;
      }

      setMessages([
        ...newMessages,
        { 
          role: "assistant", 
          content: data.answer,
          citations: data.citations
        }
      ]);
    } catch (error) {
      if (axios.isAxiosError(error) && error.response?.status === 429) {
        toast.error("AI quota exceeded. Please try again in a minute.");
        setMessages([
          ...newMessages,
          { role: "assistant", content: "I'm currently receiving too many requests. Please wait a minute and try again!" }
        ]);
      } else {
        console.error("Chat error:", error);
        setMessages([
          ...newMessages,
          { role: "assistant", content: "I encountered an error while trying to respond. Please try again." }
        ]);
      }
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-[calc(100vh-10rem)] max-w-4xl mx-auto bg-slate-900 border border-slate-800 rounded-3xl overflow-hidden shadow-2xl">
      {/* Chat Header */}
      <div className="bg-slate-900/80 border-b border-slate-800 p-4 px-6 flex items-center">
        <div className="bg-indigo-500/20 p-2 rounded-xl mr-4">
          <Bot className="w-6 h-6 text-indigo-400" />
        </div>
        <div>
          <h2 className="font-semibold text-white">Sidekick</h2>
          <p className="text-xs text-slate-400">Context-aware AI Assistant</p>
        </div>
      </div>

      {/* Chat Messages */}
      <div className="flex-1 overflow-y-auto p-6 space-y-6 scroll-smooth">
        {messages.map((msg, idx) => (
          <div key={idx} className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}>
            <div className={`flex max-w-[85%] ${msg.role === "user" ? "flex-row-reverse" : "flex-row"}`}>
              <div className={`shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
                msg.role === "user" ? "bg-indigo-600 ml-3" : "bg-slate-800 border border-slate-700 mr-3"
              }`}>
                {msg.role === "user" ? <User className="w-5 h-5 text-white" /> : <Bot className="w-5 h-5 text-indigo-400" />}
              </div>
              
              <div className="flex flex-col overflow-hidden">
                <div className={`px-5 py-3.5 rounded-2xl ${
                  msg.role === "user" 
                    ? "bg-indigo-600 text-white rounded-tr-sm" 
                    : "bg-slate-800/80 border border-slate-700/50 text-slate-200 rounded-tl-sm w-full"
                }`}>
                  {msg.role === "user" ? (
                    <div className="whitespace-pre-wrap">{msg.content}</div>
                  ) : (
                    <MarkdownRenderer content={msg.content} />
                  )}
                </div>
                
                {/* Citations */}
                {msg.citations && msg.citations.length > 0 && (
                  <div className="mt-3 space-y-2">
                    <p className="text-xs font-medium text-slate-500 uppercase tracking-wider">Sources</p>
                    {msg.citations.map((cite, i) => (
                      <div key={i} className="bg-slate-950/50 border border-slate-800/50 rounded-lg p-3 text-sm">
                        <div className="flex items-center gap-2 text-indigo-400 font-medium mb-1 text-xs">
                          <Quote className="w-3 h-3" />
                          {cite.source} (Page {cite.page})
                        </div>
                        <p className="text-slate-400 text-xs italic line-clamp-2">"{cite.text_snippet}"</p>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>
        ))}
        {isLoading && (
          <div className="flex justify-start">
            <div className="flex flex-row max-w-[80%]">
              <div className="shrink-0 w-8 h-8 rounded-full bg-slate-800 border border-slate-700 mr-3 flex items-center justify-center">
                <Bot className="w-5 h-5 text-indigo-400" />
              </div>
              <div className="px-5 py-3.5 rounded-2xl bg-slate-800/80 border border-slate-700/50 rounded-tl-sm flex items-center gap-2">
                <div className="w-2 h-2 bg-indigo-400 rounded-full animate-bounce"></div>
                <div className="w-2 h-2 bg-indigo-400 rounded-full animate-bounce" style={{ animationDelay: "0.2s" }}></div>
                <div className="w-2 h-2 bg-indigo-400 rounded-full animate-bounce" style={{ animationDelay: "0.4s" }}></div>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Chat Input */}
      <div className="p-4 bg-slate-900 border-t border-slate-800">
        <form onSubmit={handleSubmit} className="relative flex items-center">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask about your syllabus, career goals, or electives..."
            className="w-full bg-slate-950 border border-slate-700/50 rounded-full pl-6 pr-14 py-4 text-slate-200 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 transition-shadow"
            disabled={isLoading}
          />
          <button
            type="submit"
            disabled={!input.trim() || isLoading}
            className="absolute right-2 p-2.5 bg-indigo-600 hover:bg-indigo-500 text-white rounded-full transition-colors disabled:opacity-50 disabled:bg-slate-800"
          >
            <Send className="w-5 h-5 ml-0.5" />
          </button>
        </form>
      </div>
    </div>
  );
}
