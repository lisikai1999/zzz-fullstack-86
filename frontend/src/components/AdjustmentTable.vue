<template>
  <el-card shadow="hover">
    <template #header>
      <span>调整明细表</span>
    </template>
    <el-table :data="tableData" stripe size="small" style="width:100%">
      <el-table-column prop="name" label="可比案例" min-width="120" />
      <el-table-column prop="original" label="原单价(元/㎡)" width="110" align="right" />
      <el-table-column label="楼层调整" width="90" align="right">
        <template #default="{ row }">
          <span :class="adjClass(row.floor)">{{ fmtAdj(row.floor) }}</span>
        </template>
      </el-table-column>
      <el-table-column label="朝向调整" width="90" align="right">
        <template #default="{ row }">
          <span :class="adjClass(row.orientation)">{{ fmtAdj(row.orientation) }}</span>
        </template>
      </el-table-column>
      <el-table-column label="装修调整" width="90" align="right">
        <template #default="{ row }">
          <span :class="adjClass(row.decoration)">{{ fmtAdj(row.decoration) }}</span>
        </template>
      </el-table-column>
      <el-table-column label="面积调整" width="90" align="right">
        <template #default="{ row }">
          <span :class="adjClass(row.area)">{{ fmtAdj(row.area) }}</span>
        </template>
      </el-table-column>
      <el-table-column label="时间调整" width="90" align="right">
        <template #default="{ row }">
          <span :class="adjClass(row.time)">{{ fmtAdj(row.time) }}</span>
        </template>
      </el-table-column>
      <el-table-column prop="adjusted" label="调整后(元/㎡)" width="120" align="right">
        <template #default="{ row }">
          <b style="color:#e6393d">{{ row.adjusted }}</b>
        </template>
      </el-table-column>
    </el-table>
  </el-card>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({ comparables: { type: Array, default: () => [] } })

const tableData = computed(() =>
  props.comparables.map((c, i) => ({
    name: `${c.transaction.community_name} ${c.transaction.floor}F`,
    original: c.transaction.unit_price.toFixed(0),
    floor: c.adjustments.floor,
    orientation: c.adjustments.orientation,
    decoration: c.adjustments.decoration,
    area: c.adjustments.area,
    time: c.adjustments.time,
    adjusted: c.adjusted_unit_price.toFixed(0),
  }))
)

function fmtAdj(v) {
  if (v === 0) return '-'
  return (v > 0 ? '+' : '') + (v * 100).toFixed(1) + '%'
}

function adjClass(v) {
  if (v > 0) return 'adj-pos'
  if (v < 0) return 'adj-neg'
  return ''
}
</script>

<style scoped>
.adj-pos { color: #67c23a; }
.adj-neg { color: #f56c6c; }
</style>
