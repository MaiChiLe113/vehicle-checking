<template>
  <div class="page">
    <div class="card">
      <div v-if="isSuccess" class="result-success">
        <div class="icon success-icon">✓</div>
        <h1>Check-In Successful!</h1>

        <div class="details">
          <div class="detail-row">
            <span class="label">Vehicle</span>
            <span class="value">{{ vehicle }} ({{ license }})</span>
          </div>
          <div class="detail-row">
            <span class="label">Name</span>
            <span class="value">{{ user }}</span>
          </div>
          <div class="detail-row">
            <span class="label">Time</span>
            <span class="value">{{ formattedTime }}</span>
          </div>
        </div>

        <div v-if="ipWarning" class="warning-msg">
          ⚠️ IP address mismatch detected. This check-in was flagged for review.
        </div>

        <div class="done-msg">Done, you can close now, enjoy your drive.</div>
      </div>

      <div v-else class="result-error">
        <div class="icon error-icon">✕</div>
        <h1>Check-In Failed</h1>
        <p class="error-text">{{ errorMsg }}</p>
        <button class="btn btn-primary" @click="router.push('/')">Try Again</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter() // still used by error page "Try Again"

const isSuccess = computed(() => route.query.status === 'success')
const vehicle = computed(() => route.query.vehicle || '')
const license = computed(() => route.query.license || '')
const user = computed(() => route.query.user || '')
const ipWarning = computed(() => route.query.ip_warning === '1')
const errorMsg = computed(() => route.query.error || 'An error occurred.')

const formattedTime = computed(() => {
  if (!route.query.time) return ''
  try {
    return new Date(route.query.time).toLocaleString()
  } catch {
    return route.query.time
  }
})
</script>

<style scoped>
.result-success,
.result-error {
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
}

.icon {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 36px;
  font-weight: 700;
}

.success-icon {
  background: #dcfce7;
  color: #16a34a;
}

.error-icon {
  background: #fee2e2;
  color: #dc2626;
}

h1 {
  font-size: 22px;
  font-weight: 700;
}

.details {
  width: 100%;
  background: #f8fafc;
  border-radius: 12px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  text-align: left;
}

.detail-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 15px;
}

.label {
  color: #64748b;
  font-weight: 500;
}

.value {
  font-weight: 600;
  color: #1e293b;
}

.error-text {
  color: #64748b;
  font-size: 15px;
}

.warning-msg {
  width: 100%;
}

.done-msg {
  font-size: 16px;
  font-weight: 600;
  color: #16a34a;
  padding: 12px 0 4px;
}
</style>
