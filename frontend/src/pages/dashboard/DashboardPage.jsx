import DashboardLayout from "../../layouts/DashboardLayout";

import AnalyticsCard from "../../components/dashboard/AnalyticsCard";

import InterviewList from "../../components/dashboard/InterviewList";

import { useState } from "react";
import { useNavigate } from "react-router-dom";

import CategoryModal from "../../components/interview/CategoryModal";

import { useCreateInterview } from "../../hooks/useCreateInterview";

import { useAnalytics } from "../../hooks/useAnalytics";

import { useInterviews } from "../../hooks/useInterviews";
import { useDeleteInterview } from "../../hooks/useDeleteInterview";

function DashboardPage() {
  const [openModal, setOpenModal] = useState(false);

  const navigate = useNavigate();

  const handleCategorySelect = async (category) => {
    try {
      const interview = await createInterviewMutation.mutateAsync(category);

      navigate(`/interview/${interview.interview_id}`);
    } catch (error) {
      console.log(error);
    }
  };

  const handleDelete = async (interviewId) => {
  const confirmed = window.confirm(
    "Delete this interview?"
  );

  if (!confirmed) return;

  try {
   await deleteInterviewMutation.mutateAsync(interviewId);
  } catch (error) {
    console.log(error);
  }
};

  const createInterviewMutation = useCreateInterview();

  const { data: analytics, isLoading: analyticsLoading } = useAnalytics();

  const { data: interviews, isLoading: interviewsLoading } = useInterviews();
  const deleteInterviewMutation = useDeleteInterview();

  

  if (analyticsLoading || interviewsLoading) {
    return <div>Loading...</div>;
  }

  return (
    <DashboardLayout>
      <div className="space-y-8">
        <h1 className="text-3xl font-bold">Dashboard</h1>

        <div className="grid md:grid-cols-4 gap-4">
          <AnalyticsCard
            title="Total Interviews"
            value={analytics?.total_interviews}
          />

          <AnalyticsCard
            title="Technical"
            value={analytics?.average_technical_score}
          />

          <AnalyticsCard
            title="Communication"
            value={analytics?.average_communication_score}
          />

          <AnalyticsCard
            title="Confidence"
            value={analytics?.average_confidence_score}
          />
        </div>

        <button
          onClick={() => setOpenModal(true)}
          className="bg-black text-white px-5 py-3 rounded-lg cursor-pointer"
        >
          Start New Interview
        </button>

    <InterviewList
  interviews={interviews}
  onDelete={handleDelete}
/>

        
      </div>

      <CategoryModal
        isOpen={openModal}
        onClose={() => setOpenModal(false)}
        onSelect={handleCategorySelect}
      />
    </DashboardLayout>
  );
}

export default DashboardPage;
