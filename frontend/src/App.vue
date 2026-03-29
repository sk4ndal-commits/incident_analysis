<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

interface Asset {
  id: number
  name: string
  description: string
}

interface Incident {
  id: number
  title: string
  summary: string
  asset_name: string
  status: string
}

const assets = ref<Asset[]>([])
const incidents = ref<Incident[]>([])

const fetchData = async () => {
  try {
    const assetsRes = await axios.get('http://localhost:8000/api/assets/')
    assets.value = assetsRes.data
    const incidentsRes = await axios.get('http://localhost:8000/api/incidents/')
    incidents.value = incidentsRes.data
  } catch (error) {
    console.error('Error fetching data:', error)
  }
}

onMounted(() => {
  fetchData()
})
</script>

<template>
  <div>
    <h1>Incident Diagnosis System</h1>
    
    <section>
      <h2>Assets</h2>
      <ul>
        <li v-for="asset in assets" :key="asset.id">
          {{ asset.name }} - {{ asset.description }}
        </li>
      </ul>
      <p v-if="assets.length === 0">No assets found. (Run backend and add some!)</p>
    </section>

    <section>
      <h2>Incidents</h2>
      <ul>
        <li v-for="incident in incidents" :key="incident.id">
          <strong>[{{ incident.status }}] {{ incident.title }}</strong> (Asset: {{ incident.asset_name }})
          <p>{{ incident.summary }}</p>
        </li>
      </ul>
      <p v-if="incidents.length === 0">No incidents found.</p>
    </section>
  </div>
</template>

<style scoped>
section {
  margin-top: 2rem;
  text-align: left;
}
</style>
