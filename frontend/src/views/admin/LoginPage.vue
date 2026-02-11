<script setup lang="ts">
import { ref } from 'vue'

const username = ref('')
const password = ref('')
const error = ref('')

async function login() {
  // TODO: API 연동 - POST /api/v1/admin/login
  error.value = ''
}
</script>

<template>
  <div class="login-page">
    <h2>관리자 로그인</h2>
    <form @submit.prevent="login">
      <input v-model="username" type="text" placeholder="아이디" required />
      <input v-model="password" type="password" placeholder="비밀번호" required />
      <button type="submit">로그인</button>
    </form>
    <p v-if="error" class="error">{{ error }}</p>
  </div>
</template>

<style scoped>
.login-page {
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
}
button {
  padding: 0.75rem;
  background: #333;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}
.error {
  color: #e74c3c;
}
</style>
