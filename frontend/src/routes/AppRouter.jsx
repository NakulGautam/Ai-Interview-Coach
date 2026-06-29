import {
  BrowserRouter,
  Routes,
  Route,
  Navigate,
} from "react-router-dom";
import InterviewPage from "../pages/interview/InterviewPage";

import LoginPage from "../pages/auth/LoginPage";
import RegisterPage from "../pages/auth/RegisterPage";

import DashboardPage from "../pages/dashboard/DashboardPage";
import FeedbackPage from "../pages/feedback/FeedbackPage";
import ProtectedRoute from "./ProtectedRoute";

function AppRouter() {
  return (
    <BrowserRouter>
      <Routes>
        <Route
          path="/"
          element={<Navigate to="/login" replace />}
        />

        <Route
          path="/login"
          element={<LoginPage />}
        />

        <Route
          path="/register"
          element={<RegisterPage />}
        />

        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <DashboardPage />
            </ProtectedRoute>
          }
        />

        <Route
  path="/interview/:interviewId"
  element={
    <ProtectedRoute>
      <InterviewPage />
    </ProtectedRoute>
  }
/>

<Route
  path="/feedback/:id"
  element={<FeedbackPage />}
/>

      </Routes>
    </BrowserRouter>
  );
}

export default AppRouter;