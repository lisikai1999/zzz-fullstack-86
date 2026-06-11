<template>
  <div class="clustering-layout">
    <section class="map-section">
      <div ref="mapContainer" class="map-container"></div>
    </section>
    <aside class="side-panel">
      <el-card shadow="hover">
        <template #header><span>区域统计</span></template>
        <div v-if="stats" class="stats">
          <p>全区均价: <b>{{ stats.city_avg.toFixed(0) }}</b> 元/㎡</p>
          <p>价格标准差: <b>{{ stats.city_std.toFixed(0) }}</b> 元/㎡</p>
          <p>分析网格: <b>{{ stats.count }}</b> 个</p>
        </div>
      </el-card>
      <el-card shadow="hover">
        <template #header><span>价格指数</span></template>
        <PriceIndexChart :data="priceIndex" />
      </el-card>
      <el-card shadow="hover">
        <template #header><span>图例</span></template>
        <div class="legend">
          <div class="legend-bar"></div>
          <div class="legend-labels">
            <span>低价区</span>
            <span>均价</span>
            <span>高价区</span>
          </div>
        </div>
      </el-card>
    </aside>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'
import { getClustering, getPriceIndex } from '../api/index.js'
import PriceIndexChart from '../components/PriceIndexChart.vue'

const mapContainer = ref(null)
const stats = ref(null)
const priceIndex = ref([])

function zScoreToColor(z) {
  if (z <= -1.5) return '#2166ac'
  if (z <= -0.5) return '#67a9cf'
  if (z <= 0.5) return '#f7f7f7'
  if (z <= 1.5) return '#ef8a62'
  return '#b2182b'
}

onMounted(async () => {
  const [clusterResp, indexResp] = await Promise.all([
    getClustering({}),
    getPriceIndex(),
  ])

  const data = clusterResp.data
  stats.value = { city_avg: data.city_avg, city_std: data.city_std, count: data.points.length }
  priceIndex.value = indexResp.data

  const center = data.center_lat && data.center_lng
    ? [data.center_lat, data.center_lng]
    : [31.230, 121.485]

  const map = L.map(mapContainer.value).setView(center, 13)
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors',
    maxZoom: 18,
  }).addTo(map)

  data.points.forEach(p => {
    const radius = Math.max(8, Math.min(30, p.count * 4))
    L.circleMarker([p.lat, p.lng], {
      radius,
      fillColor: zScoreToColor(p.z_score),
      fillOpacity: 0.7,
      color: '#fff',
      weight: 1,
    })
      .bindPopup(
        `<div style="font-size:12px">
          <b>均价: ${p.avg_price.toFixed(0)} 元/㎡</b><br/>
          样本: ${p.count} 套<br/>
          Z值: ${p.z_score.toFixed(2)}
        </div>`
      )
      .addTo(map)
  })
})
</script>

<style scoped>
.clustering-layout {
  display: grid;
  grid-template-columns: 1fr 340px;
  gap: 12px;
  height: calc(100vh - 92px);
}
.map-section { min-height: 0; }
.map-container { width: 100%; height: 100%; border-radius: 8px; overflow: hidden; z-index: 0; }
.side-panel { display: flex; flex-direction: column; gap: 12px; overflow-y: auto; }
.stats p { margin: 6px 0; font-size: 14px; }
.legend { padding: 8px 0; }
.legend-bar {
  height: 12px;
  border-radius: 6px;
  background: linear-gradient(to right, #2166ac, #67a9cf, #f7f7f7, #ef8a62, #b2182b);
}
.legend-labels { display: flex; justify-content: space-between; font-size: 12px; color: #909399; margin-top: 4px; }
</style>
