import { Routes, Route } from "react-router-dom";

import HomePage from "./app/page";
import LoginPage from "./app/(auth)/login/page";
import SignupPage from "./app/(auth)/signup/page";
import DashboardLayout from "./app/(dashboard)/layout";
import DashboardPage from "./app/(dashboard)/dashboard/page";
import EventsPage from "./app/(dashboard)/events/page";
import InsightsPage from "./app/(dashboard)/insights/page";
import KnowledgePage from "./app/(dashboard)/knowledge/page";
import KnowledgeItemPage from "./app/(dashboard)/knowledge/[id]/page";
import ProfilePage from "./app/(dashboard)/profile/page";
import RoadmapsPage from "./app/(dashboard)/roadmaps/page";
import RoadmapItemPage from "./app/(dashboard)/roadmaps/[id]/page";
import SidekickPage from "./app/(dashboard)/sidekick/page";

function App() {
  return (
    <Routes>
      <Route path="/" element={<HomePage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/signup" element={<SignupPage />} />
      
      {/* Dashboard Routes wrapped in layout */}
      <Route element={<DashboardLayout />}>
        <Route path="/dashboard" element={<DashboardPage />} />
        <Route path="/events" element={<EventsPage />} />
        <Route path="/insights" element={<InsightsPage />} />
        <Route path="/knowledge" element={<KnowledgePage />} />
        <Route path="/knowledge/:id" element={<KnowledgeItemPage />} />
        <Route path="/profile" element={<ProfilePage />} />
        <Route path="/roadmaps" element={<RoadmapsPage />} />
        <Route path="/roadmaps/:id" element={<RoadmapItemPage />} />
        <Route path="/sidekick" element={<SidekickPage />} />
      </Route>
    </Routes>
  );
}

export default App;
