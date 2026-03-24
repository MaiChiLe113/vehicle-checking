import axios from 'axios'

const http = axios.create({ baseURL: '/api' })

export function getUsers() {
  return http.get('/users')
}

export function validateToken(vehicleId) {
  return http.post('/validate-token', { vehicle_id: vehicleId })
}

export function submitCheckIn(token, name, phone) {
  return http.post('/checkin/submit', { token, name, phone })
}
