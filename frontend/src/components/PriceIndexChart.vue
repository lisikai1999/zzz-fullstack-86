<template>
  <div ref="chartRef" style="height:300px;width:100%"></div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import * as echarts from 'echarts'

const props = defineProps({ data: { type: Array, default: () => [] } })
const chartRef = ref(null)
let chart = null

onMounted(() => {
  chart = echarts.init(chartRef.value)
  updateChart()
  window.addEventListener('resize', () => chart?.resize())
})

watch(() => props.data, updateChart, { deep: true })

function updateChart() {
  if (!chart || !props.data.length) return
  chart.setOption({
    title: { text: '房价指数走势', left: 'center', textStyle: { fontSize: 14 } },
    tooltip: { trigger: 'axis' },
    xAxis: { type: 'category', data: props.data.map(d => d.year_month) },
    yAxis: { type: 'value', min: 'dataMin', name: '指数' },
    series: [{
      type: 'line',
      data: props.data.map(d => d.index_value),
      smooth: true,
      areaStyle: { opacity: 0.15 },
      itemStyle: { color: '#409eff' },
    }],
    grid: { top: 40, bottom: 30, left: 50, right: 20 },
  })
}
</script>
