import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Cloud, Zap, DollarSign, TrendingUp, ArrowRight, Server, Database, Cpu } from 'lucide-react'

const features = [
  {
    icon: <DollarSign className="w-6 h-6 text-green-400" />,
    title: 'Cost Optimization',
    description: 'Find the cheapest deployment across 17+ cloud providers, including free tiers.',
  },
  {
    icon: <Zap className="w-6 h-6 text-yellow-400" />,
    title: 'Real-time Pricing',
    description: 'Live pricing data from all providers via Perplexity AI research.',
  },
  {
    icon: <TrendingUp className="w-6 h-6 text-blue-400" />,
    title: 'Scaling Plans',
    description: 'Get a roadmap from free tier to enterprise scale with costs at each stage.',
  },
  {
    icon: <Cpu className="w-6 h-6 text-purple-400" />,
    title: 'GPU & ML Support',
    description: 'Compare GPU pricing for ML workloads across RunPod, Lambda Labs, AWS, and more.',
  },
]

const quickOptions = [
  { label: 'Next.js + PostgreSQL SaaS', icon: <Server className="w-4 h-4" /> },
  { label: 'ML Model Serving (GPU)', icon: <Cpu className="w-4 h-4" /> },
  { label: 'Static Marketing Site', icon: <Cloud className="w-4 h-4" /> },
  { label: 'REST API with Database', icon: <Database className="w-4 h-4" /> },
]

export default function Home() {
  const [description, setDescription] = useState('')
  const navigate = useNavigate()

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (description.trim()) {
      navigate(`/analyze?q=${encodeURIComponent(description)}`)
    }
  }

  const handleQuickOption = (label: string) => {
    navigate(`/analyze?q=${encodeURIComponent(`I need to deploy a ${label}`)}`)
  }

  return (
    <div className="max-w-5xl mx-auto px-4 py-16">
      {/* Hero */}
      <div className="text-center mb-12">
        <div className="flex justify-center mb-6">
          <div className="p-4 rounded-2xl bg-blue-500/10 border border-blue-500/20">
            <Cloud className="w-16 h-16 text-blue-400" />
          </div>
        </div>
        <h1 className="text-5xl font-bold mb-4">
          <span className="bg-gradient-to-r from-blue-400 via-cyan-400 to-teal-400 bg-clip-text text-transparent">
            CloudDeploy AI
          </span>
        </h1>
        <p className="text-xl text-gray-400 max-w-2xl mx-auto">
          Describe your app. Get the cheapest deployment plan across all cloud providers —
          with real-time pricing and a scaling roadmap.
        </p>
      </div>

      {/* Main input */}
      <form onSubmit={handleSubmit} className="mb-8">
        <div className="relative">
          <textarea
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            placeholder="Describe your app... e.g., 'I'm building a SaaS with Next.js, PostgreSQL, and Redis. Expected 5K users/month. Budget under $50/mo.'"
            className="w-full h-32 bg-gray-900 border border-gray-700 rounded-xl px-5 py-4 text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
          />
          <button
            type="submit"
            disabled={!description.trim()}
            className="absolute bottom-4 right-4 bg-blue-600 hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed text-white px-6 py-2 rounded-lg font-medium flex items-center gap-2 transition-colors"
          >
            Analyze <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </form>

      {/* Quick options */}
      <div className="flex flex-wrap gap-3 justify-center mb-16">
        {quickOptions.map((opt) => (
          <button
            key={opt.label}
            onClick={() => handleQuickOption(opt.label)}
            className="flex items-center gap-2 px-4 py-2 bg-gray-900 border border-gray-700 rounded-lg text-sm text-gray-300 hover:text-white hover:border-gray-500 transition-colors"
          >
            {opt.icon}
            {opt.label}
          </button>
        ))}
      </div>

      {/* Features */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {features.map((feature) => (
          <div
            key={feature.title}
            className="p-6 bg-gray-900/50 border border-gray-800 rounded-xl"
          >
            <div className="flex items-center gap-3 mb-3">
              {feature.icon}
              <h3 className="text-lg font-semibold text-white">{feature.title}</h3>
            </div>
            <p className="text-gray-400">{feature.description}</p>
          </div>
        ))}
      </div>

      {/* Provider logos / count */}
      <div className="text-center mt-16 text-gray-500">
        <p>Comparing pricing across <span className="text-white font-semibold">17+ cloud providers</span></p>
        <p className="text-sm mt-1">
          AWS · GCP · Azure · Hetzner · DigitalOcean · Vultr · Linode · OVH · Oracle Cloud ·
          Fly.io · Railway · Render · Vercel · Netlify · Cloudflare · RunPod · Lambda Labs
        </p>
      </div>
    </div>
  )
}
