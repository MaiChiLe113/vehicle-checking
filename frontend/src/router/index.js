import { createRouter, createWebHistory } from 'vue-router'
import QRScanner from '../views/QRScanner.vue'
import CheckInForm from '../views/CheckInForm.vue'
import Result from '../views/Result.vue'

const routes = [
  { path: '/', component: QRScanner },
  { path: '/checkin', component: CheckInForm },
  { path: '/result', component: Result },
]

export default createRouter({
  history: createWebHistory(),
  routes,
})
