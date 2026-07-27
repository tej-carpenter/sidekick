
import { useState, useEffect } from "react";
import { useAuth } from "@/components/auth-provider";
import { api } from "@/lib/api";
import { Loader2, Check } from "lucide-react";
import toast from "react-hot-toast";

export default function ProfilePage() {
  const { user } = useAuth();
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);
  
  const [formData, setFormData] = useState({
    name: "",
    department: "",
    semester: "",
    cgpa: "",
    interests: "",
    career_goal: "",
  });

  useEffect(() => {
    if (user) {
      setFormData({
        name: user.name || "",
        department: user.department || "",
        semester: user.semester || "",
        cgpa: user.cgpa?.toString() || "",
        interests: user.interests || "",
        career_goal: user.career_goal || "",
      });
    }
  }, [user]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setSuccess(false);

    try {
      await api.put("/users/profile", {
        ...formData,
        cgpa: formData.cgpa ? parseFloat(formData.cgpa) : null,
      });
      setSuccess(true);
      toast.success("Profile saved! Recommendations updated.");
      setTimeout(() => setSuccess(false), 3000);
    } catch (error) {
      console.error("Failed to update profile", error);
      toast.error("Failed to update profile");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-5xl w-full grid grid-cols-1 lg:grid-cols-3 gap-8 items-start">
      <div className="lg:col-span-2 bg-slate-900 border border-slate-800 rounded-3xl p-8">
        <h2 className="text-2xl font-bold mb-6">Your Profile</h2>
        <p className="text-slate-400 mb-8">Update your academic details to get better, more personalized recommendations.</p>

        <form onSubmit={handleSubmit} className="space-y-5">
          <div>
            <label className="block text-sm font-medium text-slate-300 mb-1.5">Full Name</label>
            <input
              type="text"
              value={formData.name}
              onChange={(e) => setFormData({ ...formData, name: e.target.value })}
              className="w-full bg-slate-950 border border-slate-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500/50"
              required
            />
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            <div>
              <label className="block text-sm font-medium text-slate-300 mb-1.5">Department</label>
              <input
                type="text"
                value={formData.department}
                onChange={(e) => setFormData({ ...formData, department: e.target.value })}
                className="w-full bg-slate-950 border border-slate-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500/50"
                placeholder="e.g. Computer Science"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-300 mb-1.5">Semester</label>
              <input
                type="text"
                value={formData.semester}
                onChange={(e) => setFormData({ ...formData, semester: e.target.value })}
                className="w-full bg-slate-950 border border-slate-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500/50"
                placeholder="e.g. 6th Semester"
              />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-300 mb-1.5">CGPA</label>
            <input
              type="number"
              step="0.01"
              max="10"
              min="0"
              value={formData.cgpa}
              onChange={(e) => setFormData({ ...formData, cgpa: e.target.value })}
              className="w-full bg-slate-950 border border-slate-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500/50"
              placeholder="e.g. 8.5"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-300 mb-1.5">Interests</label>
            <textarea
              value={formData.interests}
              onChange={(e) => setFormData({ ...formData, interests: e.target.value })}
              className="w-full bg-slate-950 border border-slate-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500/50 h-24 resize-none"
              placeholder="Machine Learning, Web Development, Distributed Systems..."
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-slate-300 mb-1.5">Career Goal</label>
            <textarea
              value={formData.career_goal}
              onChange={(e) => setFormData({ ...formData, career_goal: e.target.value })}
              className="w-full bg-slate-950 border border-slate-800 rounded-xl px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500/50 h-24 resize-none"
              placeholder="Software Engineer at a top tech company..."
            />
          </div>

          <div className="pt-4 flex items-center gap-4">
            <button
              type="submit"
              disabled={loading}
              className="bg-indigo-600 hover:bg-indigo-500 text-white font-medium py-3 px-8 rounded-xl transition-all shadow-[0_0_15px_rgba(79,70,229,0.2)] hover:shadow-[0_0_25px_rgba(79,70,229,0.4)] disabled:opacity-50 flex items-center justify-center"
            >
              {loading ? <Loader2 className="w-5 h-5 animate-spin" /> : "Save Changes"}
            </button>
            {success && (
              <span className="flex items-center text-emerald-400 text-sm font-medium">
                <Check className="w-4 h-4 mr-1" /> Profile updated
              </span>
            )}
          </div>
        </form>
      </div>

      <div className="lg:col-span-1 bg-slate-900 border border-slate-800 rounded-3xl p-8 sticky top-8">
        <h3 className="text-xl font-bold mb-2">Integrations</h3>
        <p className="text-slate-400 mb-6">Connect external services to unlock more features in Sidekick.</p>
        
        <div className="bg-slate-950 border border-slate-800 rounded-2xl p-6 flex flex-col gap-4">
            <div className="flex items-center gap-4">
              <div className="bg-white p-2 rounded-xl">
                <img src="https://upload.wikimedia.org/wikipedia/commons/a/a5/Google_Calendar_icon_%282020%29.svg" alt="Google Calendar" className="w-8 h-8" />
              </div>
              <div>
                <h4 className="font-medium text-white text-lg">Google Calendar</h4>
                <p className="text-sm text-slate-400">Sync your classes, assignments, and exams automatically.</p>
              </div>
            </div>
            
            {user?.google_calendar_connected ? (
              <span className="flex items-center justify-center text-emerald-400 text-sm font-medium bg-emerald-400/10 px-4 py-2.5 rounded-xl border border-emerald-400/20 w-full mt-2">
                <Check className="w-4 h-4 mr-2" /> Connected
              </span>
            ) : (
              <button
                type="button"
                onClick={() => {
                  window.location.href = `http://localhost:8000/api/v1/auth/google/login?token=${localStorage.getItem('token')}`;
                }}
                className="bg-white hover:bg-slate-100 text-slate-900 font-medium py-2.5 px-6 rounded-xl transition-all w-full mt-2"
              >
                Connect Account
              </button>
            )}
          </div>
        </div>
      </div>
  );
}
