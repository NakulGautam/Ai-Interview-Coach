import { useLocation, useNavigate } from "react-router-dom";


function FeedbackPage() {
  const location = useLocation();
  const navigate = useNavigate();

  const feedback = location.state;

  if (!feedback) {
    return (
      <div className="p-10">
        No feedback found
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto p-8 relative">

      {/* Close Button */}
      <button
        onClick={() =>
          navigate("/dashboard", {
            replace: true,
          })
        }
        className="absolute top-6 right-6 text-2xl font-bold text-gray-500 hover:text-black cursor-pointer"
      >
        ✕
      </button>

      <h1 className="text-3xl font-bold mb-8">
        Interview Feedback
      </h1>

      <div className="grid grid-cols-3 gap-4 mb-8">

        <div className="bg-white p-6 rounded-xl shadow">
          <h3>Technical</h3>
          <p className="text-3xl font-bold">
            {feedback.technical_score}
          </p>
        </div>

        <div className="bg-white p-6 rounded-xl shadow">
          <h3>Communication</h3>
          <p className="text-3xl font-bold">
            {feedback.communication_score}
          </p>
        </div>

        <div className="bg-white p-6 rounded-xl shadow">
          <h3>Confidence</h3>
          <p className="text-3xl font-bold">
            {feedback.confidence_score}
          </p>
        </div>

      </div>

      <div className="space-y-6">

        <div>
          <h3 className="font-bold">
            Strengths
          </h3>
          <p>{feedback.strengths}</p>
        </div>

        <div>
          <h3 className="font-bold">
            Weaknesses
          </h3>
          <p>{feedback.weaknesses}</p>
        </div>

        <div>
          <h3 className="font-bold">
            Recommendations
          </h3>
          <p>
            {feedback.recommendations}
          </p>
        </div>

        <div>
          <h3 className="font-bold">
            Overall Feedback
          </h3>
          <p>
            {feedback.overall_feedback}
          </p>
        </div>

      </div>

    </div>
  );
}

export default FeedbackPage;