import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 15000,
})

export function postValuation(data) {
  return api.post('/valuation', data)
}

export function getTransactions(params) {
  return api.get('/transactions', { params })
}

export function getClustering(params) {
  return api.get('/clustering', { params })
}

export function getPriceIndex() {
  return api.get('/price-index')
}
