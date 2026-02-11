<script setup lang="ts">
import { ref, onMounted } from 'vue'

const stats = ref<any>(null)

onMounted(async () => {
  // TODO: API 연동 - GET /api/v1/admin/dashboard/stats
})
</script>

<template>
  <div class="dashboard-page">
    <h2>관리자 대시보드</h2>
    <p v-if="!stats">로딩 중...</p>
    <div v-else class="stats-grid">
      <div class="stat-card">
        <h3>구독자</h3>
        <p>{{ stats.total_subscribers }}</p>
      </div>
      <div class="stat-card">
        <h3>활성 구독</h3>
        <p>{{ stats.active_subscriptions }}</p>
      </div>
      <div class="stat-card">
        <h3>미처리 인박스</h3>
        <p>{{ stats.open_inbox_cases }}</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dashboard-page {
  max-width: 800px;
  margin: 2rem auto;
}
.stats-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin: 2rem 0;
}
.stat-card {
  background: #f8f9fa;
  border-radius: 8px;
  padding: 1.5rem;
  text-align: center;
}
.stat-card h3 {
  color: #666;
  font-size: 0.9rem;
}
.stat-card p {
  font-size: 2rem;
  font-weight: bold;
  color: #e74c3c;
}
</style>
