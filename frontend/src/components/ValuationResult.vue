<template>
  <el-card shadow="hover" class="result-card">
    <template #header>
      <span>估值结果</span>
    </template>
    <div v-if="result" class="result-body">
      <div class="price-main">
        <span class="price-value">{{ result.valuation_mid.toFixed(1) }}</span>
        <span class="price-unit">万元</span>
      </div>
      <div class="price-range">
        <span>{{ result.valuation_low.toFixed(1) }} - {{ result.valuation_high.toFixed(1) }} 万</span>
      </div>
      <div class="confidence-row">
        <span>置信度:</span>
        <el-tag :type="confidenceType" size="default">
          {{ confidenceLabel }} ({{ (result.confidence_score * 100).toFixed(0) }}%)
        </el-tag>
      </div>
      <div class="meta">
        <span>可比案例: {{ result.comparables.length }} 套</span>
      </div>
    </div>
    <el-empty v-else description="请输入房产信息并估值" :image-size="60" />
  </el-card>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({ result: Object })

const confidenceLabel = computed(() => {
  const m = { high: '高', medium: '中', low: '低' }
  return m[props.result?.confidence] || '-'
})
const confidenceType = computed(() => {
  const m = { high: 'success', medium: 'warning', low: 'danger' }
  return m[props.result?.confidence] || 'info'
})
</script>

<style scoped>
.result-card { text-align: center; }
.result-body { padding: 8px 0; }
.price-main { margin-bottom: 4px; }
.price-value { font-size: 36px; font-weight: 700; color: #e6393d; }
.price-unit { font-size: 16px; color: #606266; margin-left: 4px; }
.price-range { color: #909399; font-size: 14px; margin-bottom: 12px; }
.confidence-row { display: flex; align-items: center; justify-content: center; gap: 8px; margin-bottom: 8px; }
.meta { color: #909399; font-size: 13px; }
</style>
