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
    name: 'Zero Cost',
    users: '0 users (pre-launch)',
    cost: '$0/mo',
    description: 'Deploy for absolutely $0 — no credit card needed',
    infrastructure: [
      'Cloudflare Pages + Workers + D1 + R2 (entire free stack)',
      'OR Oracle Cloud Free (4 ARM cores, 24GB RAM forever)',
      'Supabase Free (PostgreSQL + Auth + Realtime)',
      'GitHub Actions (CI/CD, 2K min/mo free)',
    ],
  },
  {
    name: 'Early Adopters',
    users: '1 - 50 DAU (~5 concurrent)',
    cost: '$0/mo',
    description: 'First real users — still completely free',
    infrastructure: [
      'Same $0 stack — free tiers handle 50 users easily',
      'Add Sentry free (error tracking)',
      'Add custom domain ($12/yr)',
      'Automated backups via cron',
    ],
  },
  {
    name: 'Free Tier at Scale',
    users: '50 - 500 DAU',
    cost: '$0/mo',
    description: 'Push free tiers to their limits before paying',
    infrastructure: [
      'Oracle Cloud Free (handles hundreds of users)',
      'Cloudflare CDN + caching (reduce origin load)',
      'Self-hosted PostgreSQL on Oracle Free (no size limit)',
      'Redis on same free server for caching',
    ],
  },
  {
    name: 'MVP',
    users: '500 - 5K DAU',
    cost: '$15/mo',
    description: 'First paid tier for reliability and performance',
    infrastructure: [
      'Hetzner CX22 VPS ($4.49/mo)',
      'Managed DB starter tier ($10/mo)',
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
