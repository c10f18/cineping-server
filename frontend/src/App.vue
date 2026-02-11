<script setup lang="ts">
</script>

<template>
  <div id="cineping-app">
    <header class="app-header">
      <h1><router-link to="/">CinePing</router-link></h1>
      <p class="slogan">Ping the Cinema. Catch the Moment.</p>
    </header>
    <main>
      <router-view />
    </main>
    <footer class="app-footer">
      <p>&copy; 2025 CinePing</p>
    </footer>
  </div>
</template>

<style scoped>
.app-header {
  text-align: center;
  padding: 2rem 0 1rem;
}
.app-header h1 a {
  color: #e74c3c;
  text-decoration: none;
}
.slogan {
  color: #999;
  font-size: 0.9rem;
}
.app-footer {
  text-align: center;
  padding: 2rem 0;
  color: #999;
  font-size: 0.8rem;
}
</style>
