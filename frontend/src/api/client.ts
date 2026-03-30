const API_BASE = '/api'

export interface ChatResponse {
  response: string
  session_id: string
}

export interface AnalyzeRequest {
  description: string
  tech_stack?: string[]
  budget_monthly_usd?: number
  preferred_regions?: string[]
  gpu_required?: boolean
  expected_users?: number
}

export interface Provider {
  name: string
  slug: string
  website: string
  description: string
  has_free_tier: boolean
  supports_gpu: boolean
  regions: string[]
  cheapest_compute: {
    instance: string
    vcpus: number
    ram_gb: number
    monthly_usd: number
  } | null
  compute_options_count: number
  database_options_count: number
  gpu_options_count: number
}

export async function sendMessage(message: string, sessionId: string = 'default'): Promise<ChatResponse> {
  const res = await fetch(`${API_BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, session_id: sessionId }),
  })
  if (!res.ok) throw new Error(`API error: ${res.status}`)
  return res.json()
}

export async function streamMessage(
  message: string,
  sessionId: string = 'default',
  onChunk: (text: string) => void,
): Promise<void> {
  const res = await fetch(`${API_BASE}/chat/stream`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, session_id: sessionId }),
  })
  if (!res.ok) throw new Error(`API error: ${res.status}`)

  const reader = res.body?.getReader()
  if (!reader) return

  const decoder = new TextDecoder()
  while (true) {
    const { done, value } = await reader.read()
    if (done) break

    const chunk = decoder.decode(value)
    const lines = chunk.split('\n')
    for (const line of lines) {
      if (line.startsWith('data: ') && line !== 'data: [DONE]') {
        try {
          const data = JSON.parse(line.slice(6))
          if (data.text) onChunk(data.text)
        } catch {}
      }
    }
  }
}

export async function analyzeWorkload(request: AnalyzeRequest): Promise<{ analysis: string }> {
  const res = await fetch(`${API_BASE}/analyze`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(request),
  })
  if (!res.ok) throw new Error(`API error: ${res.status}`)
  return res.json()
}

export async function getProviders(filters?: { gpu_only?: boolean; free_tier_only?: boolean }): Promise<{ providers: Provider[]; total: number }> {
  const params = new URLSearchParams()
  if (filters?.gpu_only) params.set('gpu_only', 'true')
  if (filters?.free_tier_only) params.set('free_tier_only', 'true')
  const res = await fetch(`${API_BASE}/providers?${params}`)
  if (!res.ok) throw new Error(`API error: ${res.status}`)
  return res.json()
}

export async function getFreeTiers(): Promise<{ free_tiers: Record<string, any> }> {
  const res = await fetch(`${API_BASE}/free-tiers`)
  if (!res.ok) throw new Error(`API error: ${res.status}`)
  return res.json()
}

export async function compareProviders(workload: string, providers?: string): Promise<any> {
  const params = new URLSearchParams({ workload })
  if (providers) params.set('providers', providers)
  const res = await fetch(`${API_BASE}/compare?${params}`)
  if (!res.ok) throw new Error(`API error: ${res.status}`)
  return res.json()
}

export async function resetChat(sessionId: string = 'default'): Promise<void> {
  await fetch(`${API_BASE}/chat/reset`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ session_id: sessionId }),
  })
}
