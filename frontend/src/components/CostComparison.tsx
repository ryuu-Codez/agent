import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts'
import type { Provider } from '../api/client'

interface CostComparisonProps {
  providers: Provider[]
}

const COLORS = [
  '#10b981', '#22c55e', '#34d399', '#6ee7b7',
  '#3b82f6', '#60a5fa', '#93c5fd',
  '#f59e0b', '#fbbf24', '#fcd34d',
  '#8b5cf6', '#a78bfa', '#c4b5fd',
  '#ef4444', '#f87171', '#fca5a5',
  '#ec4899',
]

export default function CostComparison({ providers }: CostComparisonProps) {
  const data = providers
    .filter((p) => p.cheapest_compute && p.cheapest_compute.monthly_usd > 0)
    .map((p) => ({
      name: p.name,
      cost: p.cheapest_compute!.monthly_usd,
      specs: `${p.cheapest_compute!.vcpus} vCPU, ${p.cheapest_compute!.ram_gb}GB RAM`,
      instance: p.cheapest_compute!.instance,
    }))
    .sort((a, b) => a.cost - b.cost)

  if (data.length === 0) return null

  return (
    <div className="bg-gray-900 border border-gray-800 rounded-xl p-6">
      <h2 className="text-lg font-semibold text-white mb-4">
        Cheapest Compute Option per Provider ($/month)
      </h2>
      <div className="h-80">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data} margin={{ top: 5, right: 30, left: 20, bottom: 60 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
            <XAxis
              dataKey="name"
              tick={{ fill: '#9ca3af', fontSize: 11 }}
              angle={-45}
              textAnchor="end"
              height={80}
            />
            <YAxis
              tick={{ fill: '#9ca3af' }}
              tickFormatter={(v) => `$${v}`}
            />
            <Tooltip
              contentStyle={{
                backgroundColor: '#1f2937',
                border: '1px solid #374151',
                borderRadius: '8px',
                color: '#e5e7eb',
              }}
              formatter={(value: number, name: string, props: any) => [
                `$${value.toFixed(2)}/mo`,
                `${props.payload.instance} (${props.payload.specs})`,
              ]}
            />
            <Bar dataKey="cost" radius={[4, 4, 0, 0]}>
              {data.map((_, index) => (
                <Cell key={index} fill={COLORS[index % COLORS.length]} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  )
}
