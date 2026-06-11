<template>
  <div class="cards-container">
    <el-card v-for="(c, i) in comparables" :key="i" shadow="hover" class="comp-card">
      <div class="card-header">
        <span class="card-title">{{ c.transaction.community_name }}</span>
        <el-tag :type="scoreType(c.similarity_score)" size="small">
          相似度 {{ (c.similarity_score * 100).toFixed(0) }}%
        </el-tag>
      </div>
      <div class="card-info">
        <span>{{ c.transaction.area }}㎡</span>
        <span>{{ c.transaction.layout }}</span>
        <span>{{ c.transaction.floor }}/{{ c.transaction.total_floors }}层</span>
        <span>{{ orientLabel(c.transaction.orientation) }}</span>
        <span>{{ decorLabel(c.transaction.decoration) }}</span>
      </div>
      <div class="card-price">
        <span class="price-original">原价: {{ c.transaction.unit_price.toFixed(0) }} 元/㎡</span>
        <span class="price-adjusted">调整后: {{ c.adjusted_unit_price.toFixed(0) }} 元/㎡</span>
      </div>
      <div class="card-tags">
        <el-tag v-for="s in c.similarities" :key="s" type="success" size="small" class="tag">{{ s }}</el-tag>
        <el-tag v-for="d in c.differences" :key="d" type="warning" size="small" class="tag">{{ d }}</el-tag>
      </div>
      <div class="card-date">成交: {{ c.transaction.transaction_date }}</div>
    </el-card>
    <el-empty v-if="!comparables.length" description="暂无可比案例" />
  </div>
</template>

<script setup>
defineProps({ comparables: { type: Array, default: () => [] } })

const ORIENT_MAP = { 'south-north': '南北', south: '朝南', east: '朝东', west: '朝西', north: '朝北' }
const DECOR_MAP = { luxury: '豪装', renovated: '精装', simple: '简装', blank: '毛坯' }

function orientLabel(v) { return ORIENT_MAP[v] || v }
function decorLabel(v) { return DECOR_MAP[v] || v }
function scoreType(s) { return s > 0.7 ? 'success' : s > 0.5 ? 'warning' : 'danger' }
</script>

<style scoped>
.cards-container {
  display: flex;
  flex-direction: column;
  gap: 8px;
  overflow-y: auto;
  max-height: 100%;
}
.comp-card {
  font-size: 13px;
}
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 6px;
}
.card-title {
  font-weight: 600;
}
.card-info {
  display: flex;
  gap: 8px;
  color: #606266;
  margin-bottom: 4px;
  flex-wrap: wrap;
}
.card-price {
  display: flex;
  gap: 16px;
  margin: 4px 0;
}
.price-original {
  color: #909399;
  text-decoration: line-through;
}
.price-adjusted {
  color: #e6393d;
  font-weight: 600;
}
.card-tags {
  display: flex;
  gap: 4px;
  flex-wrap: wrap;
  margin: 4px 0;
}
.tag {
  font-size: 11px;
}
.card-date {
  color: #909399;
  font-size: 12px;
  margin-top: 4px;
}
</style>
