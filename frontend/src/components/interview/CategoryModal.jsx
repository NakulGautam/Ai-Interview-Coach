const categories = [
  "Frontend",
  "Backend",
  "MERN",
  "React",
  "Node.js",
  "Python",
  "SQL",
  "HR",
  "Mixed",
];

function CategoryModal({
  isOpen,
  onClose,
  onSelect,
}) {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black/50 flex justify-center items-center">

      <div className="bg-white rounded-xl p-6 w-full max-w-mid">

        <h2 className="text-2xl font-bold mb-4">
          Select Interview Category
        </h2>

        <div className="grid grid-cols-2 gap-3">

          {categories.map((category) => (
            <button
              key={category}
              onClick={() => onSelect(category)}
              className="border rounded-lg p-3 hover:bg-slate-100"
            >
              {category}
            </button>
          ))}

        </div>

        <button
          onClick={onClose}
          className="mt-4 w-full bg-red-500 text-white py-2 rounded"
        >
          Cancel
        </button>

      </div>
    </div>
  );
}

export default CategoryModal;