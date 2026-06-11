<template>
  <el-card shadow="hover" class="form-card">
    <template #header>
      <span>目标房产信息</span>
    </template>
    <el-form :model="form" label-width="80px" size="default">
      <el-form-item label="小区名称">
        <el-input v-model="form.community_name" placeholder="如：阳光花园" />
      </el-form-item>
      <el-row :gutter="12">
        <el-col :span="12">
          <el-form-item label="纬度">
            <el-input-number v-model="form.lat" :precision="4" :step="0.001" />
          </el-form-item>
        </el-col>
        <el-col :span="12">
          <el-form-item label="经度">
            <el-input-number v-model="form.lng" :precision="4" :step="0.001" />
          </el-form-item>
        </el-col>
      </el-row>
      <el-row :gutter="12">
        <el-col :span="12">
          <el-form-item label="面积(㎡)">
            <el-input-number v-model="form.area" :min="20" :max="500" />
          </el-form-item>
        </el-col>
        <el-col :span="12">
          <el-form-item label="户型">
            <el-select v-model="form.layout">
              <el-option value="1室1厅1卫" label="1室1厅1卫" />
              <el-option value="2室1厅1卫" label="2室1厅1卫" />
              <el-option value="2室2厅1卫" label="2室2厅1卫" />
              <el-option value="3室1厅1卫" label="3室1厅1卫" />
              <el-option value="3室2厅1卫" label="3室2厅1卫" />
              <el-option value="3室2厅2卫" label="3室2厅2卫" />
              <el-option value="4室2厅2卫" label="4室2厅2卫" />
              <el-option value="4室2厅3卫" label="4室2厅3卫" />
            </el-select>
          </el-form-item>
        </el-col>
      </el-row>
      <el-row :gutter="12">
        <el-col :span="12">
          <el-form-item label="楼层">
            <el-input-number v-model="form.floor" :min="1" :max="99" />
          </el-form-item>
        </el-col>
        <el-col :span="12">
          <el-form-item label="总楼层">
            <el-input-number v-model="form.total_floors" :min="1" :max="99" />
          </el-form-item>
        </el-col>
      </el-row>
      <el-form-item label="朝向">
        <el-select v-model="form.orientation">
          <el-option value="south-north" label="南北通透" />
          <el-option value="south" label="朝南" />
          <el-option value="east" label="朝东" />
          <el-option value="west" label="朝西" />
          <el-option value="north" label="朝北" />
        </el-select>
      </el-form-item>
      <el-form-item label="装修">
        <el-select v-model="form.decoration">
          <el-option value="luxury" label="豪装" />
          <el-option value="renovated" label="精装" />
          <el-option value="simple" label="简装" />
          <el-option value="blank" label="毛坯" />
        </el-select>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="$emit('submit', form)" :loading="loading" style="width:100%">
          开始估值
        </el-button>
      </el-form-item>
    </el-form>
  </el-card>
</template>

<script setup>
import { reactive } from 'vue'

defineProps({ loading: Boolean })
defineEmits(['submit'])

const form = reactive({
  community_name: '阳光花园',
  lat: 31.2320,
  lng: 121.4750,
  area: 90,
  floor: 10,
  total_floors: 18,
  layout: '3室2厅1卫',
  orientation: 'south',
  decoration: 'renovated',
  top_n: 10,
})
</script>

<style scoped>
.form-card {
  height: 100%;
  overflow-y: auto;
}
</style>
