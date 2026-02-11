import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(localStorage.getItem('admin_token'))
  const isLoggedIn = ref(!!token.value)

  function setToken(newToken: string) {
    token.value = newToken
    isLoggedIn.value = true
    localStorage.setItem('admin_token', newToken)
  }

  function logout() {
    token.value = null
    isLoggedIn.value = false
    localStorage.removeItem('admin_token')
  }

  return { token, isLoggedIn, setToken, logout }
})
