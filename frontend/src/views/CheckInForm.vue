<template>
  <div class="page">
    <div class="card">
      <div class="vehicle-info">
        <div class="vehicle-badge">{{ vehicleName }}</div>
        <p class="plate">{{ vehicleId }}</p>
      </div>

      <h2>Check In</h2>

      <form @submit.prevent="submit" class="form">
        <div class="field">
          <label>Name</label>
          <select v-model="name" class="input" required>
            <option value="" disabled>Select your name</option>
            <option v-for="user in users" :key="user.name" :value="user.name">
              {{ user.name }}
            </option>
          </select>
        </div>

        <div class="field">
          <label>Phone Number</label>
          <input
            v-model="phone"
            type="tel"
            placeholder="0912345678"
            class="input"
            required
          />
          <span v-if="phoneError" class="field-error">{{ phoneError }}</span>
        </div>

        <button class="btn btn-primary" type="submit" :disabled="loading">
          {{ loading ? 'Checking in…' : 'Check In' }}
        </button>
      </form>

      <div v-if="error" class="error-msg">{{ error }}</div>

      <router-link to="/" class="back-link">← Back to scanner</router-link>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getUsers, submitCheckIn } from '../services/api.js'

const route = useRoute()
const router = useRouter()

const token = route.query.token
const vehicleId = route.query.vehicle_id
const vehicleName = route.query.vehicle_name

const users = ref([])
const name = ref('')
const phone = ref('')
const loading = ref(false)
const error = ref('')

const phoneError = computed(() => {
  if (!phone.value) return ''
  if (!/^0\d{9}$/.test(phone.value)) return 'Phone must be 10 digits starting with 0'
  return ''
})

onMounted(async () => {
  try {
    const res = await getUsers()
    users.value = res.data.users
  } catch {
    error.value = 'Failed to load user list.'
  }
})

async function submit() {
  if (!name.value) { error.value = 'Please select your name.'; return }
  if (phoneError.value) { error.value = phoneError.value; return }
  if (!phone.value) { error.value = 'Please enter your phone number.'; return }

  error.value = ''
  loading.value = true

  try {
    const res = await submitCheckIn(token, name.value, phone.value)
    const { check_in, ip_warning } = res.data
    router.push({
      path: '/result',
      query: {
        status: 'success',
        vehicle: check_in.vehicle,
        license: check_in.license_plate,
        user: check_in.user,
        time: check_in.check_in_time,
        ip_warning: ip_warning ? '1' : '0',
      },
    })
  } catch (err) {
    const detail = err.response?.data?.detail
    if (err.response?.status === 401) {
      error.value = detail === 'Token expired'
        ? 'Session expired. Please scan the QR code again.'
        : 'Invalid session. Please scan the QR code again.'
    } else if (err.response?.status === 400) {
      error.value = 'Name and phone number do not match. Please try again.'
    } else {
      error.value = 'Something went wrong. Please try again.'
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.vehicle-info {
  text-align: center;
  margin-bottom: 20px;
}

.vehicle-badge {
  display: inline-block;
  background: #eff6ff;
  color: #2563eb;
  padding: 8px 18px;
  border-radius: 20px;
  font-weight: 700;
  font-size: 16px;
}

.plate {
  color: #64748b;
  margin-top: 6px;
  font-size: 14px;
}

h2 {
  font-size: 20px;
  font-weight: 700;
  margin-bottom: 20px;
}

.form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

label {
  font-size: 14px;
  font-weight: 600;
  color: #374151;
}

.input {
  width: 100%;
  padding: 12px 16px;
  border: 1.5px solid #e2e8f0;
  border-radius: 10px;
  font-size: 16px;
  outline: none;
  background: white;
  transition: border-color 0.2s;
  appearance: auto;
}

.input:focus {
  border-color: #2563eb;
}

.field-error {
  font-size: 12px;
  color: #dc2626;
}

.back-link {
  display: block;
  text-align: center;
  margin-top: 20px;
  color: #64748b;
  text-decoration: none;
  font-size: 14px;
}

.back-link:hover {
  color: #2563eb;
}
</style>
