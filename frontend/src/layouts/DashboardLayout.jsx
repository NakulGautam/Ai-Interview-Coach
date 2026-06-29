import { useAuth } from "../context/AuthContext";

function DashboardLayout({
  children,
}) {
  const { user, logout } = useAuth();

  return (
    <div className="min-h-screen bg-slate-100">
      <nav className="bg-white shadow px-6 py-4 flex justify-between">
        <h1 className="font-bold text-xl">
          AI Interview Coach
        </h1>

        <div className="flex gap-4 items-center">
          <span>
            {user?.name}
          </span>

          <button
            onClick={logout}
            className="bg-red-500 text-white px-4 py-2 rounded"
          >
            Logout
          </button>
        </div>
      </nav>

      <main className="p-6">
        {children}
      </main>
    </div>
  );
}

export default DashboardLayout;