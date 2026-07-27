
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { toast } from "react-hot-toast";
import { Calendar, Trash2, Clock } from "lucide-react";

interface Event {
  id: string;
  title: string;
  description: string;
  event_date: string;
  source_type: string;
  status: string;
  created_at: string;
  recurrence?: string;
  is_synced: boolean;
}

export default function EventsPage() {
  const [events, setEvents] = useState<Event[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchEvents = async () => {
    try {
      const { data } = await api.get("/events");
      setEvents(data);
    } catch (e) {
      toast.error("Failed to load events");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchEvents();
  }, []);

  const handleDelete = async (id: string) => {
    try {
      await api.delete(`/events/${id}`);
      setEvents(events.filter(e => e.id !== id));
      toast.success("Event deleted");
    } catch (e) {
      toast.error("Failed to delete event");
    }
  };

  const handleSync = async (id: string) => {
    try {
      const { data } = await api.post(`/events/${id}/sync-calendar`);
      toast.success("Added to Google Calendar!");
      if (data.link) {
        window.open(data.link, '_blank');
      }
      fetchEvents(); // Refresh to show synced state
    } catch (e: any) {
      if (e.response?.status === 400 && e.response?.data?.detail?.includes("connected")) {
        toast.error("Please connect your Google Calendar in Profile first");
      } else {
        toast.error(e.response?.data?.detail || "Failed to sync to Calendar");
      }
    }
  };

  if (loading) {
    return (
      <div className="flex h-full items-center justify-center">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-500"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6 max-w-4xl">
      <div className="flex justify-between items-center">
        <div>
          <h2 className="text-2xl font-bold">Upcoming Events</h2>
          <p className="text-slate-400">Manage your deadlines and schedules</p>
        </div>
      </div>

      {events.length === 0 ? (
        <div className="text-center py-20 bg-slate-900/50 rounded-2xl border border-slate-800">
          <Calendar className="w-12 h-12 text-slate-500 mx-auto mb-4" />
          <h3 className="text-xl font-semibold mb-2">No upcoming events</h3>
          <p className="text-slate-400">Events extracted from your documents and chats will appear here.</p>
        </div>
      ) : (
        <div className="grid gap-4 md:grid-cols-2">
          {events.map((event) => (
            <div key={event.id} className="p-5 bg-slate-900/50 border border-slate-800 rounded-2xl hover:border-slate-700 transition-colors">
              <div className="flex justify-between items-start mb-3">
                <h3 className="font-semibold text-lg line-clamp-1">{event.title}</h3>
                <button 
                  onClick={() => handleDelete(event.id)}
                  className="text-slate-500 hover:text-red-400 transition-colors p-1"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              </div>
              <p className="text-sm text-slate-400 mb-4 line-clamp-2 min-h-[40px]">
                {event.description || "No details provided"}
              </p>
              <div className="flex items-center gap-4 text-xs font-medium mt-3 flex-wrap">
                <span className="flex items-center gap-1.5 text-indigo-400 bg-indigo-500/10 px-2 py-1 rounded-md">
                  <Clock className="w-3.5 h-3.5" />
                  {event.event_date}
                </span>
                <span className="flex items-center gap-1.5 text-emerald-400 bg-emerald-500/10 px-2 py-1 rounded-md">
                  {event.status}
                </span>
                {event.recurrence && (
                  <span className="flex items-center gap-1.5 text-orange-400 bg-orange-500/10 px-2 py-1 rounded-md">
                    Repeating
                  </span>
                )}
                <span className="text-slate-500 ml-auto">
                  Source: {event.source_type}
                </span>
              </div>
              <div className="mt-4 pt-4 border-t border-slate-800 flex justify-end">
                <button
                  onClick={() => handleSync(event.id)}
                  disabled={event.is_synced}
                  className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
                    event.is_synced 
                      ? 'bg-slate-800 text-slate-500 cursor-not-allowed'
                      : 'bg-indigo-600 hover:bg-indigo-500 text-white'
                  }`}
                >
                  <Calendar className="w-4 h-4" />
                  {event.is_synced ? 'Added to Calendar' : 'Add to Calendar'}
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
