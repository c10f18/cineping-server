import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'home',
    component: () => import('../views/public/SubscribePage.vue'),
  },
  {
    path: '/verify/:token',
    name: 'verify',
    component: () => import('../views/public/VerifyPage.vue'),
  },
  {
    path: '/cancel/:token',
    name: 'cancel',
    component: () => import('../views/public/CancelPage.vue'),
  },
  {
    path: '/admin/login',
    name: 'admin-login',
    component: () => import('../views/admin/LoginPage.vue'),
  },
  {
    path: '/admin',
    name: 'admin-dashboard',
    component: () => import('../views/admin/DashboardPage.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
