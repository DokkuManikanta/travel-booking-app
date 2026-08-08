import { useEffect, useState } from 'react'
import { api, getToken } from '../api.js'
import { useNavigate } from 'react-router-dom'

function todayPlus(days) {
  const d = new Date()
  d.setDate(d.getDate() + days)
  return d.toISOString().slice(0, 10)
}

export default function Hotels() {
  const [city, setCity] = useState('')
  const [hotels, setHotels] = useState([])
  const [checkIn, setCheckIn] = useState(todayPlus(3))
  const [checkOut, setCheckOut] = useState(todayPlus(5))
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')
  const navigate = useNavigate()

  async function loadHotels(params = {}) {
    try {
      const data = await api.searchHotels(params)
      setHotels(data)
    } catch (err) {
      setError(err.message)
    }
  }

  useEffect(() => {
    loadHotels()
  }, [])

  function handleSearch(e) {
    e.preventDefault()
    loadHotels(city ? { city } : {})
  }

  async function handleBook(hotelId) {
    if (!getToken()) {
      navigate('/login')
      return
    }
    setError('')
    setMessage('')
    try {
      await api.bookHotel({
        hotel_id: hotelId,
        check_in: new Date(checkIn).toISOString(),
        check_out: new Date(checkOut).toISOString(),
        guests: 1,
      })
      setMessage('Hotel booked! Check My Bookings.')
      loadHotels(city ? { city } : {})
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div>
      <h1>Search hotels</h1>
      <form className="card" onSubmit={handleSearch}>
        <div className="grid" style={{ gridTemplateColumns: '1fr 1fr 1fr auto', alignItems: 'end' }}>
          <div className="form-group" style={{ marginBottom: 0 }}>
            <label>City</label>
            <input value={city} onChange={(e) => setCity(e.target.value)} placeholder="e.g. Goa" />
          </div>
          <div className="form-group" style={{ marginBottom: 0 }}>
            <label>Check-in</label>
            <input type="date" value={checkIn} onChange={(e) => setCheckIn(e.target.value)} />
          </div>
          <div className="form-group" style={{ marginBottom: 0 }}>
            <label>Check-out</label>
            <input type="date" value={checkOut} onChange={(e) => setCheckOut(e.target.value)} />
          </div>
          <button className="btn" type="submit">Search</button>
        </div>
      </form>

      {message && <div className="card" style={{ color: 'var(--success)' }}>{message}</div>}
      {error && <div className="error-text">{error}</div>}

      {hotels.length === 0 && <p className="muted">No hotels found.</p>}

      {hotels.map((h) => (
        <div className="card row" key={h.id}>
          <div>
            <h2>{h.name} · {h.city}</h2>
            <p className="muted">{h.address}</p>
            <p className="muted">★ {h.rating.toFixed(1)} · {h.rooms_available} rooms left</p>
          </div>
          <div style={{ textAlign: 'right' }}>
            <p style={{ fontWeight: 700, fontSize: '1.1rem' }}>₹{h.price_per_night.toFixed(2)}<span className="muted">/night</span></p>
            <button className="btn" onClick={() => handleBook(h.id)} disabled={h.rooms_available < 1}>
              Book
            </button>
          </div>
        </div>
      ))}
    </div>
  )
}
