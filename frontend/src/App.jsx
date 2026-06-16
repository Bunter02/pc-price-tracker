import { useState, useEffect } from "react"
import axios from "axios"
import ProductCard from "./components/ProductCard"
import DealsPanel from "./components/DealsPanel"

const API = import.meta.env.VITE_API_URL || "http://localhost:8000"

export default function App() {
  const [products, setProducts] = useState([])
  const [deals, setDeals] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    Promise.all([
      axios.get(`${API}/products`),
      axios.get(`${API}/deals`)
    ]).then(([prodRes, dealRes]) => {
      setProducts(prodRes.data)
      setDeals(dealRes.data)
      setLoading(false)
    })
  }, [])

  if (loading) return (
    <div className="min-h-screen bg-gray-950 flex items-center justify-center text-gray-400">
      Loading prices...
    </div>
  )

  return (
    <div className="min-h-screen bg-gray-950 text-gray-100">
      <header className="bg-gray-900 border-b border-gray-800 px-6 py-4">
        <h1 className="text-2xl font-bold text-blue-400">⚙ PC Price Tracker</h1>
        <p className="text-sm text-gray-400">Updated every 6 hours</p>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-8">
        <section className="mb-10">
          <h2 className="text-xl font-semibold mb-4">🔥 Today's Best Deals</h2>
          <DealsPanel deals={deals} />
        </section>

        <section>
          <h2 className="text-xl font-semibold mb-4">All Components</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {products.map(p => <ProductCard key={p.id} product={p} />)}
          </div>
        </section>
      </main>
    </div>
  )
}