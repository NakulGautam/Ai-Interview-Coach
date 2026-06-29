function InterviewList({
  interviews,
  onDelete,
}) {

  return (
    <div className="bg-white rounded-xl shadow p-6">
      <h2 className="font-bold text-xl mb-4">
        Previous Interviews
      </h2>

      <div className="space-y-3">
        {interviews?.map((item) => (
          <div
  key={item.id}
  className="border rounded-lg p-4 flex justify-between items-center"
>
  <div>
    <p className="font-semibold">
      {item.category}
    </p>

    <p className="text-sm text-gray-500">
      {item.status}
    </p>
  </div>

  <button
    onClick={() => onDelete(item.id)}
    className="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded-lg"
  >
    Delete
  </button>
</div>
        ))}
      </div>
    </div>
  );
}

export default InterviewList;