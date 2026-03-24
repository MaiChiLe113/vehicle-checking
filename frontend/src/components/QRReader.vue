<template>
  <div class="qr-reader">
    <QrcodeStream
      v-if="!cameraError"
      :constraints="{ facingMode: 'environment' }"
      @detect="onDetect"
      @error="onError"
      @camera-on="onCameraOn"
    >
      <div v-if="loading" class="qr-overlay">
        <div class="spinner"></div>
        <p>Starting camera…</p>
      </div>
    </QrcodeStream>

    <div v-if="cameraError" class="qr-error">
      <p>{{ cameraError }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { QrcodeStream } from 'vue-qrcode-reader'

const emit = defineEmits(['decoded'])

const loading = ref(true)
const cameraError = ref('')

function onCameraOn() {
  loading.value = false
}

function onDetect(detectedCodes) {
  if (detectedCodes.length > 0) {
    emit('decoded', detectedCodes[0].rawValue)
  }
}

function onError(err) {
  loading.value = false
  if (err.name === 'NotAllowedError') {
    cameraError.value = 'Camera access denied. Please allow camera permission and reload.'
  } else if (err.name === 'NotFoundError') {
    cameraError.value = 'No camera found on this device.'
  } else {
    cameraError.value = `Camera error: ${err.message}`
  }
}
</script>

<style scoped>
.qr-reader {
  width: 100%;
  border-radius: 12px;
  overflow: hidden;
  background: #000;
  aspect-ratio: 1;
  position: relative;
}

.qr-overlay {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.6);
  color: white;
  gap: 12px;
}

.spinner {
  width: 36px;
  height: 36px;
  border: 3px solid rgba(255, 255, 255, 0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.qr-error {
  padding: 24px;
  text-align: center;
  color: #dc2626;
  font-size: 14px;
}
</style>
