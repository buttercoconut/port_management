<template>
  <div>
    <h2>Ship List</h2>
    <table>
      <thead>
        <tr>
          <th>IMO</th>
          <th>Name</th>
          <th>ETA</th>
          <th>ETD</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="ship in ships" :key="ship.id">
          <td>{{ ship.imo }}</td>
          <td>{{ ship.name }}</td>
          <td>{{ ship.eta }}</td>
          <td>{{ ship.etd }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../api/ship'

const ships = ref([])

const fetchShips = async () => {
  const res = await api.get('/ships')
  ships.value = res.data
}

onMounted(fetchShips)
</script>
