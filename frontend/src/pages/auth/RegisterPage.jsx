import { useState } from "react";
import { registerUser } from "../../services/authService";
import { useNavigate } from "react-router-dom";
import { useEffect } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";

function RegisterPage() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    password: "",
  });

  const { user } = useAuth();

useEffect(() => {
  if (user) {
    navigate("/dashboard");
  }
}, [user]);

  const handleChange = (e) => {
    setFormData((prev) => ({
      ...prev,
      [e.target.name]: e.target.value,
    }));
  };

  const navigate = useNavigate();

  const handleSubmit = async () => {
  try {
    await registerUser(formData);

    navigate("/login");
  } catch (error) {
    console.log(error);
    alert("Registration Failed");
  }
};

  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-100">
      <div className="bg-white p-8 rounded-xl shadow-md w-full max-w-md">
        <h1 className="text-3xl font-bold text-center mb-6">
          Register
        </h1>

        <div className="space-y-4">
          <input
            type="text"
            name="name"
            placeholder="Name"
            value={formData.name}
            onChange={handleChange}
            className="w-full border rounded-lg p-3"
          />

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
  className="w-full bg-black text-white py-3 rounded-lg"
>
  Register
</button>

<div className="mt-6 text-center">
  <p className="text-gray-600">
    Already have an account?{" "}
    <Link
      to="/login"
      className="text-blue-600 hover:underline font-semibold"
    >
      Login
    </Link>
  </p>
</div>
        </div>
      </div>
    </div>
  );
}

export default RegisterPage;