export default function QueryInput({ onSubmit }) {
    const [query, setQuery] = React.useState('');

    return (
        <div className="max-w-3xl mx-auto px-4">
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
                <label className="block text-sm font-medium text-gray-700 mb-2">
                    Enter your financial research query
                </label>
                <textarea
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    placeholder="e.g., Compare the financial health of major IT services companies"
                    rows="3"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent"
                />
                <div className="mt-3 text-xs text-gray-500">
                    Supported sectors: <span className="font-medium">IT</span> and <span className="font-medium">Pharma</span>
                </div>
                <button
                    onClick={() => onSubmit(query)}
                    disabled={!query.trim()}
                    className="mt-4 w-full bg-primary hover:bg-blue-700 text-white font-medium py-3 px-4 rounded-lg disabled:opacity-50 disabled:cursor-not-allowed transition"
                >
                    🔍 Generate Research Plan
                </button>
            </div>

            <div className="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
                {[
                    "Analyze pharma R&D spending trends",
                    "Compare TCS and Infosys cloud revenue",
                    "Impact of AI on Indian IT services margins"
                ].map((example, i) => (
                    <button
                        key={i}
                        onClick={() => {
                            setQuery(example);
                            onSubmit(example);
                        }}
                        className="text-left p-4 bg-gray-50 hover:bg-gray-100 border border-gray-200 rounded-lg text-sm"
                    >
                        💡 {example}
                    </button>
                ))}
            </div>
        </div>
    );
}