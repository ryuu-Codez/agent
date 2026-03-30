# CloudDeploy AI

AI-powered cloud deployment expert agent that finds the most cost-effective way to deploy any workload across 17+ cloud providers.

## Features

- **Cost Optimization** — Finds the cheapest deployment across AWS, GCP, Azure, Hetzner, DigitalOcean, Vultr, Linode, OVH, Oracle Cloud, Fly.io, Railway, Render, Vercel, Netlify, Cloudflare, RunPod, and Lambda Labs
- **Real-time Pricing** — Fetches live pricing data via Perplexity API
- **All Workloads** — Web apps, APIs, databases, ML models, GPU workloads, static sites, edge functions
- **Scaling Plans** — Roadmap from free tier to enterprise with costs at each stage
- **Free Tier Guide** — Comprehensive free tier catalog (Oracle's 4 ARM cores + 24GB RAM!)
- **CLI + Web Dashboard** — Power-user CLI and visual React dashboard with cost charts

## Quick Start

### Prerequisites
```bash
# Python 3.11+
pip install -e .

# Set API keys
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY and PERPLEXITY_API_KEY
```

### CLI Usage
```bash
# Interactive chat with the deployment expert
cloud-deploy chat

# Quick analysis
cloud-deploy analyze -d "Next.js app with PostgreSQL, 5K monthly users, budget $50/mo"

# Compare providers
cloud-deploy compare -w "2 vCPU 4GB RAM VPS" -p aws,hetzner,digitalocean,vultr

# Show free tiers
cloud-deploy free-tiers

# List all providers
cloud-deploy providers
```

### Web Dashboard
```bash
# Start the backend
cloud-deploy serve

# In another terminal, start the frontend
cd frontend
npm install
npm run dev

# Open http://localhost:5173
```

## Architecture

```
cloud_deploy_agent/
├── agent/          # Claude-powered AI agent (orchestrator, tools, prompts)
├── providers/      # 17 cloud provider modules with pricing data
├── pricing/        # Perplexity API client, SQLite cache, pricing engine
├── knowledge/      # Deployment strategies, free tiers, workload profiles
├── scaling/        # Scaling pattern analyzer
└── api/            # FastAPI backend for web dashboard

frontend/           # React + Vite + TailwindCSS dashboard
```

## Supported Providers

| Provider | Cheapest | Free Tier | GPU |
|----------|----------|-----------|-----|
| Hetzner | $3.79/mo (2 vCPU, 4GB) | No | No |
| DigitalOcean | $4.00/mo | No | Yes |
| Oracle Cloud | $0/mo (4 ARM cores, 24GB!) | Yes (always free) | Yes |
| AWS | Free tier (12 months) | Yes | Yes |
| GCP | Free tier (always free e2-micro) | Yes | Yes |
| Cloudflare | $0/mo (Workers, Pages, R2) | Yes (always free) | Yes |
| Fly.io | $3.19/mo | Yes | Yes |
| Vercel | $0/mo (hobby) | Yes | No |
| RunPod | $0.20/hr (GPU) | No | Yes |
| + 8 more... | | | |

## Tech Stack

- **Backend**: Python 3.11+, Anthropic SDK, FastAPI, SQLite
- **Frontend**: React, Vite, TypeScript, TailwindCSS, Recharts
- **AI**: Claude (via Anthropic API) for intelligent analysis
- **Research**: Perplexity API for real-time pricing data
