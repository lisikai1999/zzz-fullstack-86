<template>
  <div ref="mapContainer" class="map-container"></div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

const props = defineProps({
  target: Object,
  comparables: { type: Array, default: () => [] },
  showRadius: { type: Boolean, default: true },
})

const mapContainer = ref(null)
let map = null
let layerGroup = null

onMounted(() => {
  const center = props.target
    ? [props.target.lat, props.target.lng]
    : [31.232, 121.475]

  map = L.map(mapContainer.value).setView(center, 14)
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors',
    maxZoom: 18,
  }).addTo(map)

  layerGroup = L.layerGroup().addTo(map)
  renderAll()
})

watch(() => props.target, renderAll, { deep: true })
watch(() => props.comparables, renderAll, { deep: true })

function renderAll() {
  if (!map || !layerGroup) return
  layerGroup.clearLayers()
  renderTarget()
  renderRadius()
  renderComparables()
}

function renderTarget() {
  if (!props.target) return
  const icon = L.divIcon({
    className: '',
    html: '<div style="width:16px;height:16px;background:#e6393d;border-radius:50%;border:3px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,0.3);"></div>',
    iconSize: [16, 16],
    iconAnchor: [8, 8],
  })
  L.marker([props.target.lat, props.target.lng], { icon })
    .bindPopup('<b>目标房产</b>')
    .addTo(layerGroup)
  map.setView([props.target.lat, props.target.lng], 14)
}

function renderRadius() {
  if (!props.target || !props.showRadius) return
  L.circle([props.target.lat, props.target.lng], {
    radius: 1000,
    color: '#4264fb',
    weight: 2,
    dashArray: '6 4',
    fillColor: '#4264fb',
    fillOpacity: 0.06,
  }).addTo(layerGroup)
}

function renderComparables() {
  props.comparables.forEach((c) => {
    const tx = c.transaction
    const score = c.similarity_score
    const color = score > 0.7 ? '#67c23a' : score > 0.5 ? '#e6a23c' : '#f56c6c'
    const icon = L.divIcon({
      className: '',
      html: `<div style="width:12px;height:12px;background:${color};border-radius:50%;border:2px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,0.3);"></div>`,
      iconSize: [12, 12],
      iconAnchor: [6, 6],
    })
    L.marker([tx.lat, tx.lng], { icon })
      .bindPopup(
        `<div style="font-size:12px;">
          <b>${tx.community_name}</b><br/>
          ${tx.area}㎡ | ${tx.layout} | ${tx.floor}/${tx.total_floors}层<br/>
          单价: ${tx.unit_price.toFixed(0)}元/㎡<br/>
          相似度: ${(score * 100).toFixed(0)}%
        </div>`
      )
      .addTo(layerGroup)
  })
}
</script>

<style scoped>
.map-container {
  width: 100%;
  height: 100%;
  min-height: 400px;
  border-radius: 8px;
  overflow: hidden;
  z-index: 0;
}
</style>
