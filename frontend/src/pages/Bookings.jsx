import { useEffect, useState } from 'react'
import { api } from '../api.js'

export default function Bookings() {
  const [bookings, setBookings] = useState([])
  const [error, setError] = useState('')

  async function load() {
    try {
      const data = await api.myBookings()
      setBookings(data)
    } catch (err) {
      setError(err.message)
    }
  }

  useEffect(() => {
    load()
  }, [])

  async function handleCancel(id) {
    setError('')
    try {
      await api.cancelBooking(id)
      load()
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <div>
      <h1>My bookings</h1>
      {error && <div className="error-text">{error}</div>}
      {bookings.length === 0 && <p className="muted">No bookings yet.</p>}

      {bookings.map((b) => (
        <div className="card row" key={b.id}>
          <div>
            <h2>
              {b.booking_type === 'flight' ? `Flight booking #${b.flight_id}` : `Hotel booking #${b.hotel_id}`}
              {' '}
              <span className={`badge ${b.status}`}>{b.status}</span>
            </h2>
            {b.booking_type === 'hotel' && b.check_in && (
              <p className="muted">
                {new Date(b.check_in).toLocaleDateString()} → {new Date(b.check_out).toLocaleDateString()}
              </p>
            )}
            <p className="muted">
              {b.booking_type === 'flight' ? 'Passengers' : 'Guests'}: {b.passengers_or_guests}
            </p>
          </div>
          <div style={{ textAlign: 'right' }}>
            <p style={{ fontWeight: 700 }}>₹{b.total_price.toFixed(2)}</p>
            {b.status === 'confirmed' && (
              <button className="btn danger" onClick={() => handleCancel(b.id)}>Cancel</button>
            )}
          </div>
        </div>
      ))}
    </div>
  )
}
