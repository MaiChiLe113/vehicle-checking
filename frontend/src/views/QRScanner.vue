<template>
  <div class="page">
    <div class="card">
      <div class="header">
        <div class="icon">🚗</div>
        <h1>Vehicle Check-In</h1>
        <p class="subtitle">Scan QR code to begin</p>
      </div>

      <QRReader @decoded="handleScan" />

      <div class="divider">
        <span>or enter manually</span>
      </div>

      <div class="manual-input">
        <input
          v-model="manualId"
          type="text"
          placeholder="Vehicle ID (e.g. VH-001)"
          class="input"
          @keyup.enter="handleManual"
        />
        <button class="btn btn-primary" :disabled="loading || !manualId.trim()" @click="handleManual">
          {{ loading ? 'Loading…' : 'Submit' }}
        </button>
      </div>

      <div v-if="error" class="error-msg">{{ error }}</div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import QRReader from '../components/QRReader.vue'
import { validateToken } from '../services/api.js'

const router = useRouter()
const manualId = ref('')
const loading = ref(false)
const error = ref('')

async function handleScan(vehicleId) {
  await processVehicleId(vehicleId.trim())
}

async function handleManual() {
  await processVehicleId(manualId.value.trim())
}

async function processVehicleId(vehicleId) {
  if (!vehicleId || loading.value) return
  error.value = ''
  loading.value = true
  try {
    const res = await validateToken(vehicleId)
    const { token, vehicle_id, vehicle_name } = res.data
    router.push({
      path: '/checkin',
      query: { token, vehicle_id, vehicle_name },
    })
  } catch (err) {
    if (err.response?.status === 404) {
      error.value = 'Vehicle not found. Check the ID and try again.'
    } else {
      error.value = 'Something went wrong. Please try again.'
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.header {
  text-align: center;
  margin-bottom: 24px;
}

.icon {
  font-size: 48px;
  margin-bottom: 8px;
}

h1 {
  font-size: 24px;
  font-weight: 700;
  color: #1e293b;
}

.subtitle {
  color: #64748b;
  margin-top: 4px;
  font-size: 15px;
}

.divider {
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 20px 0;
  color: #94a3b8;
  font-size: 13px;
}

.divider::before,
.divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background: #e2e8f0;
}

.manual-input {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.input {
  width: 100%;
  padding: 12px 16px;
  border: 1.5px solid #e2e8f0;
  border-radius: 10px;
  font-size: 16px;
  outline: none;
  transition: border-color 0.2s;
}

.input:focus {
  border-color: #2563eb;
}
</style>
