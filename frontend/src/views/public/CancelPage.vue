<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const message = ref('구독 취소 처리 중...')

onMounted(async () => {
  // TODO: API 연동 - DELETE /api/v1/subscriptions/{cancel_token}
  message.value = '구독이 취소되었습니다.'
})
</script>

<template>
  <div class="cancel-page">
    <h2>구독 취소</h2>
    <p>{{ message }}</p>
  </div>
</template>

<style scoped>
.cancel-page {
  max-width: 400px;
  margin: 2rem auto;
  text-align: center;
}
</style>
