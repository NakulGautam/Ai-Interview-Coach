import { useState } from "react";
import { loginUser } from "../../services/authService";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";
import { useEffect } from "react";
import { Link } from "react-router-dom";

function LoginPage() {
  const [formData, setFormData] = useState({
    email: "",
    password: "",
  });

  const handleChange = (e) => {
    setFormData((prev) => ({
      ...prev,
      [e.target.name]: e.target.value,
    }));
  };

  const { user } = useAuth();

useEffect(() => {
  if (user) {
    navigate("/dashboard");
  }
}, [user]);

  const navigate = useNavigate();

const { loadUser } = useAuth();

const handleSubmit = async () => {
  try {
    const response = await loginUser(formData);

    localStorage.setItem(
      "token",
      response.access_token
    );

    await loadUser();

    navigate("/dashboard");
  } catch (error) {
    if (error.response?.status === 401) {
    alert("Account not found or incorrect password.\nPlease register first or check your credentials.");
  } else {
    alert("Something went wrong. Please try again.");
  }

  console.error(error);
}
};

  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-100">
      <div className="bg-white p-8 rounded-xl shadow-md w-full max-w-md">
        <h1 className="text-3xl font-bold text-center mb-6">
          Login
        </h1>

        <div className="space-y-4">
          <input
            type="email"
            name="email"
            placeholder="Email"
            value={formData.email}
            onChange={handleChange}
            className="w-full border rounded-lg p-3"
          />

          <input
            type="password"
            name="password"
            placeholder="Password"
            value={formData.password}
            onChange={handleChange}
            className="w-full border rounded-lg p-3"
          />

         <button
  onClick={handleSubmit}
  className="w-full bg-black text-white py-3 rounded-lg cursor-pointer"
>
  Login
</button>

<div className="mt-6 text-center">
  <p className="text-gray-600">
    Don't have an account?{" "}
    <Link
      to="/register"
      className="text-blue-600 hover:underline font-semibold"
    >
      Register
    </Link>
  </p>
</div>
        </div>
      </div>
    </div>
  );
}

export default LoginPage;