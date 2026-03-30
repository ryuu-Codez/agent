import { ExternalLink, Gift, Cpu, Server, Database } from 'lucide-react'
import type { Provider } from '../api/client'

interface ProviderCardProps {
  provider: Provider
}

export default function ProviderCard({ provider }: ProviderCardProps) {
  const cheapest = provider.cheapest_compute

  return (
    <div className="bg-gray-900 border border-gray-800 rounded-xl p-5 hover:border-gray-700 transition-colors">
      <div className="flex items-start justify-between mb-3">
        <div>
          <h3 className="text-lg font-semibold text-white">{provider.name}</h3>
          <p className="text-sm text-gray-400">{provider.description}</p>
        </div>
        <a
          href={provider.website}
          target="_blank"
          rel="noopener noreferrer"
          className="text-gray-500 hover:text-gray-300 transition-colors"
        >
          <ExternalLink className="w-4 h-4" />
        </a>
      </div>

      {/* Badges */}
      <div className="flex gap-2 mb-4">
        {provider.has_free_tier && (
          <span className="flex items-center gap-1 text-xs px-2 py-1 rounded-full bg-green-500/10 text-green-400 border border-green-500/20">
            <Gift className="w-3 h-3" /> Free Tier
          </span>
        )}
        {provider.supports_gpu && (
          <span className="flex items-center gap-1 text-xs px-2 py-1 rounded-full bg-purple-500/10 text-purple-400 border border-purple-500/20">
            <Cpu className="w-3 h-3" /> GPU
          </span>
        )}
      </div>

      {/* Cheapest option */}
      {cheapest && (
        <div className="bg-gray-800/50 rounded-lg p-3 mb-3">
          <p className="text-xs text-gray-500 mb-1">Cheapest compute option</p>
          <div className="flex items-baseline justify-between">
            <span className="text-2xl font-bold text-green-400">
              ${cheapest.monthly_usd.toFixed(2)}
              <span className="text-sm text-gray-400 font-normal">/mo</span>
            </span>
            <span className="text-sm text-gray-400">
              {cheapest.vcpus} vCPU · {cheapest.ram_gb}GB
            </span>
          </div>
          <p className="text-xs text-gray-500 mt-1">{cheapest.instance}</p>
        </div>
      )}

      {/* Stats */}
      <div className="flex gap-4 text-xs text-gray-500">
        <span className="flex items-center gap-1">
          <Server className="w-3 h-3" />
          {provider.compute_options_count} compute
        </span>
        <span className="flex items-center gap-1">
          <Database className="w-3 h-3" />
          {provider.database_options_count} database
        </span>
        {provider.gpu_options_count > 0 && (
          <span className="flex items-center gap-1">
            <Cpu className="w-3 h-3" />
            {provider.gpu_options_count} GPU
          </span>
        )}
      </div>
    </div>
  )
}
