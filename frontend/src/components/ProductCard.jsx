import { useState, useEffect } from "react"
import axios from "axios"
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts"

const API = import.meta.env.VITE_API_URL || "http://localhost:8000"

export default function ProductCard({ product }) {
  const [prices, setPrices] = useState([])
  const [history, setHistory] = useState([])
  const [expanded, setExpanded] = useState(false)

  useEffect(() => {
    axios.get(`${API}/products/${product.id}`)
      .then(res => setPrices(res.data.prices || []))
  }, [product.id])

  const loadHistory = (retailer) => {
    axios.get(`${API}/products/${product.id}/history?retailer=${retailer}&days=30`)
      .then(res => setHistory(res.data.map(r => ({
        date: new Date(r.scraped_at).toLocaleDateString(),
        price: r.price
      }))))
    setExpanded(true)
  }

  const best = prices
    .filter(p => p.in_stock && p.price)
    .sort((a, b) => a.price - b.price)[0]

  return (
    <div className="bg-gray-900 rounded-xl border border-gray-800 p-4">
      <h3 className="font-semibold text-white">{product.name}</h3>
      <span className="text-xs text-blue-400 uppercase tracking-wide">{product.category}</span>

      {best ? (
        <p className="mt-2 text-green-400 font-bold text-lg">
          Best: £{best.price.toFixed(2)} @ {best.retailer}
        </p>
      ) : (
        <p className="mt-2 text-gray-500 text-sm">No prices yet</p>
      )}

      <div className="mt-3 space-y-1">
        {prices.map(p => (
          <div
            key={p.retailer}
            className="flex justify-between text-sm cursor-pointer hover:text-blue-300"
            onClick={() => loadHistory(p.retailer)}
          >
            <span className={p.in_stock ? "text-gray-300" : "text-gray-600"}>
              {p.retailer}
            </span>
            <span className={p.in_stock ? "text-white" : "text-gray-600"}>
              {p.price ? `£${p.price.toFixed(2)}` : "N/A"}
              {!p.in_stock && " (OOS)"}
            </span>
          </div>
        ))}
      </div>

      {expanded && history.length > 0 && (
        <div className="mt-4">
          <p className="text-xs text-gray-400 mb-1">Price history (30 days) — click a retailer above to load</p>
          <ResponsiveContainer width="100%" height={120}>
            <LineChart data={history}>
              <XAxis dataKey="date" hide />
              <YAxis domain={["auto", "auto"]} hide />
              <Tooltip formatter={v => `£${v}`} />
              <Line type="monotone" dataKey="price" stroke="#60a5fa" dot={false} strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  )
}