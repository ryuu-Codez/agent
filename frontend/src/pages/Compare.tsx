import { useState, useEffect } from 'react'
import { BarChart3, Loader2, Server, Gift } from 'lucide-react'
import { getProviders, getFreeTiers, type Provider } from '../api/client'
import ProviderCard from '../components/ProviderCard'
import CostComparison from '../components/CostComparison'

export default function Compare() {
  const [providers, setProviders] = useState<Provider[]>([])
  const [freeTiers, setFreeTiers] = useState<Record<string, any>>({})
  const [loading, setLoading] = useState(true)
  const [filter, setFilter] = useState<'all' | 'free_tier' | 'gpu'>('all')

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    setLoading(true)
    try {
      const [providerData, freeTierData] = await Promise.all([
        getProviders(),
        getFreeTiers(),
      ])
      setProviders(providerData.providers)
      setFreeTiers(freeTierData.free_tiers)
    } catch (error) {
      console.error('Failed to load data:', error)
    } finally {
      setLoading(false)
    }
  }

  const filteredProviders = providers.filter((p) => {
    if (filter === 'free_tier') return p.has_free_tier
    if (filter === 'gpu') return p.supports_gpu
    return true
  })

  const sortedProviders = [...filteredProviders].sort((a, b) => {
    const aPrice = a.cheapest_compute?.monthly_usd ?? Infinity
    const bPrice = b.cheapest_compute?.monthly_usd ?? Infinity
    return aPrice - bPrice
  })

  if (loading) {
    return (
      <div className="flex items-center justify-center h-[calc(100vh-4rem)]">
        <Loader2 className="w-8 h-8 animate-spin text-blue-400" />
      </div>
    )
  }

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-white mb-2">Provider Comparison</h1>
        <p className="text-gray-400">Compare pricing across all cloud providers, sorted by cost</p>
      </div>

      {/* Filters */}
      <div className="flex gap-3 mb-8">
        {[
          { key: 'all' as const, label: 'All Providers', icon: <Server className="w-4 h-4" /> },
          { key: 'free_tier' as const, label: 'Free Tier', icon: <Gift className="w-4 h-4" /> },
          { key: 'gpu' as const, label: 'GPU', icon: <BarChart3 className="w-4 h-4" /> },
        ].map((f) => (
          <button
            key={f.key}
            onClick={() => setFilter(f.key)}
            className={`flex items-center gap-2 px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
              filter === f.key
                ? 'bg-blue-600 text-white'
                : 'bg-gray-800 text-gray-300 hover:text-white hover:bg-gray-700'
            }`}
          >
            {f.icon}
            {f.label}
          </button>
        ))}
      </div>

      {/* Cost comparison chart */}
      {sortedProviders.length > 0 && (
        <div className="mb-8">
          <CostComparison providers={sortedProviders} />
        </div>
      )}

      {/* Provider cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {sortedProviders.map((provider) => (
          <ProviderCard key={provider.slug} provider={provider} />
        ))}
      </div>
    </div>
  )
}
