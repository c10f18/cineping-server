<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const message = ref('이메일 인증 중...')

onMounted(async () => {
  // TODO: API 연동 - POST /api/v1/verify/{token}
  message.value = '이메일 인증이 완료되었습니다.'
})
</script>

<template>
  <div class="verify-page">
    <h2>이메일 인증</h2>
    <p>{{ message }}</p>
  </div>
</template>

<style scoped>
.verify-page {
  max-width: 400px;
  margin: 2rem auto;
  text-align: center;
}
</style>
