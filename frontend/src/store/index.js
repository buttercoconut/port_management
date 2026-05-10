import { defineStore } from 'pinia'
import axios from 'axios'

export const useShipStore = defineStore('ship', {
  state: () => ({
    ships: [],
  }),
  actions: {
    async fetchShips() {
      const response = await axios.get('/api/ships')
      this.ships = response.data
    },
  },
})
