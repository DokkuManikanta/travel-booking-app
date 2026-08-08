import { useEffect, useState } from 'react'
import { api, getToken } from '../api.js'
import { useNavigate } from 'react-router-dom'

export default function Flights() {
  const [origin, setOrigin] = useState('')
  const [destination, setDestination] = useState('')
  const [flights, setFlights] = useState([])
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')
  const navigate = useNavigate()

  async function loadFlights(params = {}) {
    try {
      const data = await api.searchFlights(params)
      setFlights(data)
    } catch (err) {
      setError(err.message)
    }
  }

  useEffect(() => {
    loadFlights()
  }, [])

  function handleSearch(e) {
    e.preventDefault()
    const params = {}
    if (origin) params.origin_city = origin
    if (destination) params.destination_city = destination
    loadFlights(params)
  }

  async function handleBook(flightId) {
    if (!getToken()) {
      navigate('/login')
      return
    }
    setError('')
    setMessage('')
    try {
      await api.bookFlight({ flight_id: flightId, passengers: 1 })
      setMessage('Flight booked! Check My Bookings.')
      loadFlights({ origin_city: origin, destination_city: destination })
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div>
      <h1>Search flights</h1>
      <form className="card" onSubmit={handleSearch}>
        <div className="grid" style={{ gridTemplateColumns: '1fr 1fr auto', alignItems: 'end' }}>
          <div className="form-group" style={{ marginBottom: 0 }}>
            <label>From</label>
            <input value={origin} onChange={(e) => setOrigin(e.target.value)} placeholder="e.g. Bengaluru" />
          </div>
          <div className="form-group" style={{ marginBottom: 0 }}>
            <label>To</label>
            <input value={destination} onChange={(e) => setDestination(e.target.value)} placeholder="e.g. Delhi" />
          </div>
          <button className="btn" type="submit">Search</button>
        </div>
      </form>

      {message && <div className="card" style={{ color: 'var(--success)' }}>{message}</div>}
      {error && <div className="error-text">{error}</div>}

      {flights.length === 0 && <p className="muted">No flights found.</p>}

      {flights.map((f) => (
        <div className="card row" key={f.id}>
          <div>
            <h2>{f.airline}: {f.origin_city} → {f.destination_city}</h2>
            <p className="muted">
              Departs {new Date(f.departure_time).toLocaleString()} · Arrives {new Date(f.arrival_time).toLocaleString()}
            </p>
            <p className="muted">{f.seats_available} seats left</p>
          </div>
          <div style={{ textAlign: 'right' }}>
            <p style={{ fontWeight: 700, fontSize: '1.1rem' }}>₹{f.price.toFixed(2)}</p>
            <button className="btn" onClick={() => handleBook(f.id)} disabled={f.seats_available < 1}>
              Book
            </button>
          </div>
        </div>
      ))}
    </div>
  )
}
