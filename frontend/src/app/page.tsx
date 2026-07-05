import { Link } from "react-router-dom";
import { ArrowRight, BookOpen, GraduationCap, Sparkles } from "lucide-react";

export default function LandingPage() {
  return (
    <div className="flex flex-col min-h-screen bg-slate-950 text-white selection:bg-indigo-500/30">
      <header className="px-6 lg:px-14 h-20 flex items-center border-b border-white/10 backdrop-blur-md fixed top-0 w-full z-50">
        <div className="flex items-center gap-2 font-bold text-2xl tracking-tighter">
          <GraduationCap className="h-8 w-8 text-indigo-500" />
          <span>Sidekick</span>
        </div>
        <nav className="ml-auto flex gap-6 sm:gap-8 items-center">
          <Link to="/login" className="text-sm font-medium text-slate-300 hover:text-white transition-colors">
            Sign In
          </Link>
          <Link to="/signup"
            className="text-sm font-medium bg-indigo-600 hover:bg-indigo-500 text-white px-5 py-2.5 rounded-full transition-all shadow-[0_0_20px_rgba(79,70,229,0.3)] hover:shadow-[0_0_30px_rgba(79,70,229,0.5)]"
          >
            Get Started
          </Link>
        </nav>
      </header>
      <main className="flex-1 flex flex-col items-center justify-center pt-32 pb-20 px-4 sm:px-6 lg:px-8 text-center">
        <div className="relative inline-flex items-center gap-2 px-3 py-1 rounded-full bg-indigo-500/10 border border-indigo-500/20 text-indigo-300 text-sm font-medium mb-8">
          <Sparkles className="w-4 h-4" />
          <span>Your AI Assistant</span>
        </div>
        <h1 className="text-5xl md:text-7xl font-extrabold tracking-tight max-w-4xl bg-clip-text text-transparent bg-gradient-to-b from-white to-white/60 mb-6">
          Navigate your academic journey with precision
        </h1>
        <p className="text-lg md:text-xl text-slate-400 max-w-2xl mb-10 leading-relaxed">
          Upload your documents, define your goals, and let GenAI craft your perfect roadmap to success. Never feel lost in your curriculum again.
        </p>
        <div className="flex flex-col sm:flex-row gap-4">
          <Link to="/signup"
            className="inline-flex items-center justify-center gap-2 bg-white text-slate-950 px-8 py-4 rounded-full font-semibold text-lg hover:bg-slate-200 transition-colors"
          >
            Start Your Journey
            <ArrowRight className="w-5 h-5" />
          </Link>
          <Link to="/login"
            className="inline-flex items-center justify-center gap-2 bg-slate-900 border border-slate-800 text-white px-8 py-4 rounded-full font-semibold text-lg hover:bg-slate-800 transition-colors"
          >
            Sign In to Dashboard
          </Link>
        </div>

        <div className="mt-32 grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mx-auto text-left">
          <div className="bg-slate-900/50 border border-slate-800 p-8 rounded-3xl">
            <div className="bg-indigo-500/20 w-12 h-12 rounded-2xl flex items-center justify-center mb-6">
              <BookOpen className="text-indigo-400 w-6 h-6" />
            </div>
            <h3 className="text-xl font-bold mb-3 text-white">Document Intelligence</h3>
            <p className="text-slate-400">Upload your syllabus and regulations. We extract, vectorize, and understand your academic context automatically.</p>
          </div>
          <div className="bg-slate-900/50 border border-slate-800 p-8 rounded-3xl">
            <div className="bg-emerald-500/20 w-12 h-12 rounded-2xl flex items-center justify-center mb-6">
              <Sparkles className="text-emerald-400 w-6 h-6" />
            </div>
            <h3 className="text-xl font-bold mb-3 text-white">RAG Powered Chat</h3>
            <p className="text-slate-400">Ask any question about your curriculum and get precise, cited answers directly from your uploaded materials.</p>
          </div>
          <div className="bg-slate-900/50 border border-slate-800 p-8 rounded-3xl">
            <div className="bg-amber-500/20 w-12 h-12 rounded-2xl flex items-center justify-center mb-6">
              <GraduationCap className="text-amber-400 w-6 h-6" />
            </div>
            <h3 className="text-xl font-bold mb-3 text-white">Personalized Roadmaps</h3>
            <p className="text-slate-400">Get step-by-step guidance tailored to your CGPA, semester, and career goals to land your dream job.</p>
          </div>
        </div>
      </main>
      <footer className="py-8 text-center text-slate-500 border-t border-slate-800/50">
        <p>© {new Date().getFullYear()} Sidekick. Academic Platform.</p>
      </footer>
    </div>
  );
}
