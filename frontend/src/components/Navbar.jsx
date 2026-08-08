import { Link, useNavigate } from 'react-router-dom'
import { getToken } from '../api.js'

export default function Navbar() {
  const navigate = useNavigate()
  const loggedIn = Boolean(getToken())

  function logout() {
    localStorage.removeItem('token')
    navigate('/login')
  }

  return (
    <div className="navbar">
      <Link to="/flights" className="brand">✈ TravelBook</Link>
      <nav>
        <Link to="/flights">Flights</Link>
        <Link to="/hotels">Hotels</Link>
        {loggedIn && <Link to="/bookings">My Bookings</Link>}
        {loggedIn ? (
          <button className="btn secondary" onClick={logout}>Logout</button>
        ) : (
          <>
            <Link to="/login">Login</Link>
            <Link to="/register" className="btn">Sign up</Link>
          </>
        )}
      </nav>
    </div>
  )
}
