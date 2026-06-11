import { createApp } from 'vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import App from './App.vue'
import { createRouter, createWebHistory } from 'vue-router'
import ValuationView from './views/ValuationView.vue'
import ClusteringView from './views/ClusteringView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'valuation', component: ValuationView },
    { path: '/clustering', name: 'clustering', component: ClusteringView },
  ],
})

const app = createApp(App)
app.use(ElementPlus)
app.use(router)
app.mount('#app')
