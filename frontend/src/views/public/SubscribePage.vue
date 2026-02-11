<script setup lang="ts">
import { ref } from 'vue'

const email = ref('')
const message = ref('')

async function subscribe() {
  // TODO: API 연동
  message.value = '구독 신청이 완료되었습니다. 이메일을 확인해주세요.'
}
</script>

<template>
  <div class="subscribe-page">
    <h2>예매 오픈 알림 구독</h2>
    <form @submit.prevent="subscribe">
      <input v-model="email" type="email" placeholder="이메일 주소" required />
      <button type="submit">알림 신청</button>
    </form>
    <p v-if="message" class="message">{{ message }}</p>
  </div>
</template>

<style scoped>
.subscribe-page {
  max-width: 400px;
  margin: 2rem auto;
  text-align: center;
}
form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin: 1rem 0;
}
input {
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
}
button {
  padding: 0.75rem;
  background: #e74c3c;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 1rem;
  cursor: pointer;
}
.message {
  color: #27ae60;
  margin-top: 1rem;
}
</style>
