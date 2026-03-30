import { TrendingUp, DollarSign, Users, ChevronRight } from 'lucide-react'

interface ScalingStage {
  name: string
  users: string
  cost: string
  description: string
  infrastructure: string[]
}

interface ScalingPlanProps {
  stages?: ScalingStage[]
}

const DEFAULT_STAGES: ScalingStage[] = [
  {
    name: 'Free Tier',
    users: '0 - 500 DAU',
    cost: '$0/mo',
    description: 'Validate your idea with free resources',
    infrastructure: [
      'Oracle Cloud Free (4 ARM cores, 24GB RAM)',
      'Cloudflare Pages + Workers (frontend + API)',
      'Supabase Free (500MB PostgreSQL)',
    ],
  },
  {
    name: 'MVP',
    users: '500 - 5K DAU',
    cost: '$15/mo',
    description: 'First paid infrastructure for reliable production',
    infrastructure: [
      'Hetzner CX22 VPS ($4.49/mo)',
      'Managed DB starter tier',
      'Cloudflare CDN (free)',
    ],
  },
  {
    name: 'Growth',
    users: '5K - 50K DAU',
    cost: '$100/mo',
    description: 'Scale for growing user base',
    infrastructure: [
      '2-3 VPS behind load balancer',
      'DB with read replica',
      'Redis cache + CDN',
    ],
  },
  {
    name: 'Scale',
    users: '50K - 500K DAU',
    cost: '$800/mo',
    description: 'Enterprise-grade with high availability',
    infrastructure: [
      'Container orchestration (K8s/ECS)',
      'Multi-AZ managed database',
      'Redis cluster + Object storage',
    ],
  },
  {
    name: 'Enterprise',
    users: '500K+ DAU',
    cost: '$5,000+/mo',
    description: 'Multi-region, globally distributed',
    infrastructure: [
      'Multi-region K8s clusters',
      'Global DB with regional replicas',
      'Edge caching + dedicated SRE',
    ],
  },
]

export default function ScalingPlan({ stages = DEFAULT_STAGES }: ScalingPlanProps) {
  return (
    <div className="bg-gray-900 border border-gray-800 rounded-xl p-6">
      <h2 className="text-lg font-semibold text-white mb-6 flex items-center gap-2">
        <TrendingUp className="w-5 h-5 text-blue-400" />
        Scaling Roadmap
      </h2>
      <div className="space-y-4">
        {stages.map((stage, i) => (
          <div key={stage.name} className="relative">
            {/* Connection line */}
            {i < stages.length - 1 && (
              <div className="absolute left-4 top-12 w-0.5 h-full bg-gray-800" />
            )}
            <div className="flex gap-4">
              {/* Stage indicator */}
              <div className="flex-shrink-0 w-8 h-8 rounded-full bg-blue-600 flex items-center justify-center text-white text-sm font-bold z-10">
                {i + 1}
              </div>
              {/* Content */}
              <div className="flex-1 pb-4">
                <div className="flex items-baseline justify-between mb-1">
                  <h3 className="font-semibold text-white">{stage.name}</h3>
                  <span className="text-green-400 font-mono text-sm">{stage.cost}</span>
                </div>
                <div className="flex items-center gap-4 text-xs text-gray-500 mb-2">
                  <span className="flex items-center gap-1">
                    <Users className="w-3 h-3" /> {stage.users}
                  </span>
                </div>
                <p className="text-sm text-gray-400 mb-2">{stage.description}</p>
                <ul className="space-y-1">
                  {stage.infrastructure.map((item) => (
                    <li key={item} className="flex items-center gap-2 text-xs text-gray-500">
                      <ChevronRight className="w-3 h-3 text-gray-600" />
                      {item}
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
