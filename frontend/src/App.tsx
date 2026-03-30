import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom'
import { Cloud, MessageSquare, BarChart3, Server } from 'lucide-react'
import Home from './pages/Home'
import Analyze from './pages/Analyze'
import Compare from './pages/Compare'

function Navbar() {
  return (
    <nav className="border-b border-gray-800 bg-gray-900/50 backdrop-blur-sm sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <Link to="/" className="flex items-center gap-2">
            <Cloud className="w-8 h-8 text-blue-400" />
            <span className="text-xl font-bold bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
              CloudDeploy AI
            </span>
          </Link>
          <div className="flex items-center gap-6">
            <Link to="/analyze" className="flex items-center gap-2 text-gray-300 hover:text-white transition-colors">
              <MessageSquare className="w-4 h-4" />
              Analyze
            </Link>
            <Link to="/compare" className="flex items-center gap-2 text-gray-300 hover:text-white transition-colors">
              <BarChart3 className="w-4 h-4" />
              Compare
            </Link>
          </div>
        </div>
      </div>
    </nav>
  )
}

export default function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-950">
        <Navbar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/analyze" element={<Analyze />} />
          <Route path="/compare" element={<Compare />} />
        </Routes>
      </div>
    </Router>
  )
}
