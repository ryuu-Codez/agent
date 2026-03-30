import { useState, useEffect, useRef } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Send, RotateCcw, Loader2 } from 'lucide-react'
import { streamMessage, resetChat } from '../api/client'
import Chat from '../components/Chat'

interface Message {
  role: 'user' | 'assistant'
  content: string
}

export default function Analyze() {
  const [searchParams] = useSearchParams()
  const [messages, setMessages] = useState<Message[]>([])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [hasInitialized, setHasInitialized] = useState(false)
  const inputRef = useRef<HTMLTextAreaElement>(null)

  // Auto-send initial query from URL params
  useEffect(() => {
    const query = searchParams.get('q')
    if (query && !hasInitialized) {
      setHasInitialized(true)
      handleSend(query)
    }
  }, [searchParams, hasInitialized])

  const handleSend = async (messageText?: string) => {
    const text = messageText || input.trim()
    if (!text || isLoading) return

    setInput('')
    setMessages((prev) => [...prev, { role: 'user', content: text }])
    setIsLoading(true)

    // Add empty assistant message that we'll stream into
    setMessages((prev) => [...prev, { role: 'assistant', content: '' }])

    try {
      await streamMessage(text, 'analyze', (chunk) => {
        setMessages((prev) => {
          const updated = [...prev]
          const last = updated[updated.length - 1]
          if (last.role === 'assistant') {
            last.content += chunk
          }
          return [...updated]
        })
      })
    } catch (error) {
      setMessages((prev) => {
        const updated = [...prev]
        const last = updated[updated.length - 1]
        if (last.role === 'assistant') {
          last.content = 'Error: Could not connect to the API. Make sure the backend is running on port 8000.'
        }
        return [...updated]
      })
    } finally {
      setIsLoading(false)
    }
  }

  const handleReset = async () => {
    await resetChat('analyze')
    setMessages([])
    setHasInitialized(false)
    inputRef.current?.focus()
  }

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  return (
    <div className="flex flex-col h-[calc(100vh-4rem)]">
      {/* Chat area */}
      <div className="flex-1 overflow-y-auto">
        {messages.length === 0 ? (
          <div className="flex items-center justify-center h-full">
            <div className="text-center text-gray-500">
              <p className="text-lg mb-2">Describe your deployment needs</p>
              <p className="text-sm">e.g., "I need to deploy a Django app with PostgreSQL for 10K monthly users"</p>
            </div>
          </div>
        ) : (
          <Chat messages={messages} />
        )}
      </div>

      {/* Input area */}
      <div className="border-t border-gray-800 bg-gray-900/50 p-4">
        <div className="max-w-4xl mx-auto flex gap-3">
          <button
            onClick={handleReset}
            className="p-3 text-gray-400 hover:text-white hover:bg-gray-800 rounded-lg transition-colors"
            title="Reset conversation"
          >
            <RotateCcw className="w-5 h-5" />
          </button>
          <div className="flex-1 relative">
            <textarea
              ref={inputRef}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Ask about deployment, pricing, scaling..."
              className="w-full bg-gray-800 border border-gray-700 rounded-lg px-4 py-3 text-white placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
              rows={1}
              disabled={isLoading}
            />
          </div>
          <button
            onClick={() => handleSend()}
            disabled={!input.trim() || isLoading}
            className="p-3 bg-blue-600 hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed text-white rounded-lg transition-colors"
          >
            {isLoading ? <Loader2 className="w-5 h-5 animate-spin" /> : <Send className="w-5 h-5" />}
          </button>
        </div>
      </div>
    </div>
  )
}
