<template>
  <el-container class="app-container">
    <el-header class="app-header">
      <h1 class="app-title">房产自动估值系统</h1>
      <el-menu mode="horizontal" :default-active="currentRoute" router>
        <el-menu-item index="/">估值分析</el-menu-item>
        <el-menu-item index="/clustering">地价聚类</el-menu-item>
      </el-menu>
    </el-header>
    <el-main class="app-main">
      <router-view />
    </el-main>
  </el-container>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const currentRoute = computed(() => route.path)
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
html, body, #app {
  height: 100%;
  font-family: 'PingFang SC', 'Microsoft YaHei', sans-serif;
}
.app-container {
  height: 100%;
}
.app-header {
  display: flex;
  align-items: center;
  gap: 24px;
  border-bottom: 1px solid #e4e7ed;
  padding: 0 20px;
}
.app-title {
  font-size: 18px;
  color: #303133;
  white-space: nowrap;
}
.app-main {
  padding: 16px;
  height: calc(100vh - 60px);
  overflow: auto;
}
</style>
