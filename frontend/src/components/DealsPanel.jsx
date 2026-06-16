export default function DealsPanel({ deals }) {
  if (!deals.length) return (
    <p className="text-gray-500">No deals found yet — prices will appear after the first scrape.</p>
  )

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {deals.map((deal, i) => (
        <div key={i} className="bg-gray-900 border border-green-800 rounded-xl p-4">
          <span className="text-xs text-green-400 uppercase tracking-wide">Best Deal</span>
          <h3 className="font-semibold text-white mt-1">{deal.product.name}</h3>
          <p className="text-green-400 font-bold text-xl mt-1">£{deal.best_price.toFixed(2)}</p>
          <p className="text-gray-400 text-sm">at {deal.best_retailer}</p>
          {deal.best_url && (
            <a href={deal.best_url} target="_blank" rel="noopener noreferrer"
              className="inline-block mt-3 text-sm text-blue-400 hover:text-blue-300 underline">
              View Deal →
            </a>
          )}
        </div>
      ))}
    </div>
  )
}