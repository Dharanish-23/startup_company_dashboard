import { BrowserRouter, Routes, Route } from "react-router-dom";
import DashboardLayout from "./components/DashboardLayout";

import Dashboard from "./pages/Dashboard";
import FundraisingTracker from "./pages/FundraisingTracker";
import Profile from "./pages/Profile";
import TeamManagement from "./pages/TeamManagement";
import MilestoneTracking from "./pages/MilestoneTracking";
import ProductRoadmap from "./pages/ProductRoadmap";
import LegalCompliance from "./pages/LegalCompliance";
import MyClients from "./pages/MyClients";
import Schemes from "./pages/Schemes";




function App() {
  return (
    
      <BrowserRouter>
        <Routes>
          {/* Dashboard */}
          <Route
            path="/"
            element={
              <DashboardLayout>
                <Dashboard />
              </DashboardLayout>
            }
          />

          <Route
            path="/milestones"
            element={
              <DashboardLayout>
                <MilestoneTracking />
              </DashboardLayout>
            }
          />

          <Route
            path="/fundraising"
            element={
              <DashboardLayout>
                <FundraisingTracker />
              </DashboardLayout>
            }
          />

          <Route
            path="/profile"
            element={
              <DashboardLayout>
                <Profile />
              </DashboardLayout>
            }
          />

          <Route
            path="/team"
            element={
              <DashboardLayout>
                <TeamManagement />
              </DashboardLayout>
            }
          />

          {/* ✅ MY CLIENTS ROUTE */}
          <Route
            path="/clients"
            element={
              <DashboardLayout>
                <MyClients />
              </DashboardLayout>
            }
          />

          <Route
            path="/roadmap"
            element={
              <DashboardLayout>
                <ProductRoadmap />
              </DashboardLayout>
            }
          />

          <Route
            path="/legal"
            element={
              <DashboardLayout>
                <LegalCompliance />
              </DashboardLayout>
            }
          />

          <Route
            path="/schemes"
            element={
              <DashboardLayout>
                <Schemes />
              </DashboardLayout>
            }
          />

        </Routes>
      </BrowserRouter>
    
  );
}

export default App;
