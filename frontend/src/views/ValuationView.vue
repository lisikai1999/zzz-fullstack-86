<template>
  <div class="valuation-layout">
    <aside class="left-panel">
      <PropertyForm :loading="loading" @submit="handleSubmit" />
    </aside>
    <section class="center-panel">
      <MapView :target="target" :comparables="comparables" />
    </section>
    <aside class="right-panel">
      <ValuationResult :result="result" />
      <ComparableCards :comparables="comparables" />
    </aside>
    <footer class="bottom-panel" v-if="comparables.length">
      <AdjustmentTable :comparables="comparables" />
    </footer>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { postValuation } from '../api/index.js'
import PropertyForm from '../components/PropertyForm.vue'
import MapView from '../components/MapView.vue'
import ValuationResult from '../components/ValuationResult.vue'
import ComparableCards from '../components/ComparableCards.vue'
import AdjustmentTable from '../components/AdjustmentTable.vue'

const loading = ref(false)
const result = ref(null)
const target = ref(null)
const comparables = computed(() => result.value?.comparables || [])

async function handleSubmit(form) {
  loading.value = true
  target.value = { lat: form.lat, lng: form.lng }
  try {
    const resp = await postValuation(form)
    result.value = resp.data
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.valuation-layout {
  display: grid;
  grid-template-columns: 300px 1fr 320px;
  grid-template-rows: 1fr auto;
  gap: 12px;
  height: calc(100vh - 92px);
}
.left-panel {
  grid-row: 1 / 3;
  overflow-y: auto;
}
.center-panel {
  min-height: 0;
}
.right-panel {
  display: flex;
  flex-direction: column;
  gap: 12px;
  overflow-y: auto;
}
.bottom-panel {
  grid-column: 2 / 4;
}
</style>
