const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api";

function getToken() {
  return localStorage.getItem("token");
}

async function request(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  const token = getToken();
  if (token) headers["Authorization"] = `Bearer ${token}`;

  const res = await fetch(`${API_URL}${path}`, { ...options, headers });
  if (!res.ok) {
    let detail = "Request failed";
    try {
      const data = await res.json();
      detail = data.detail || detail;
    } catch (e) {}
    throw new Error(detail);
  }
  if (res.status === 204) return null;
  return res.json();
}

export const api = {
  register: (payload) => request("/auth/register", { method: "POST", body: JSON.stringify(payload) }),
  login: (payload) => request("/auth/login", { method: "POST", body: JSON.stringify(payload) }),
  searchFlights: (params) => request(`/flights?${new URLSearchParams(params)}`),
  searchHotels: (params) => request(`/hotels?${new URLSearchParams(params)}`),
  bookFlight: (payload) => request("/bookings/flights", { method: "POST", body: JSON.stringify(payload) }),
  bookHotel: (payload) => request("/bookings/hotels", { method: "POST", body: JSON.stringify(payload) }),
  myBookings: () => request("/bookings/me"),
  cancelBooking: (id) => request(`/bookings/${id}/cancel`, { method: "POST" }),
};

export { getToken };
