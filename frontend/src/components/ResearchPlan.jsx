import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

export default function ResearchPlan({ query, plan, onApprove }) {
    return (
        <div className="max-w-4xl mx-auto px-4">
            <div className="mb-6">
                <h2 className="text-lg font-semibold text-gray-800">Your Query</h2>
                <div className="mt-2 p-4 bg-gray-50 rounded-lg border border-gray-200">
                    <p className="text-gray-700 italic">"{query}"</p>
                </div>
            </div>

            <div className="bg-blue-50 border border-blue-200 rounded-xl p-6 mb-8">
                <div className="flex items-center gap-2 mb-3">
                    <span className="bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded font-medium">Research Plan</span>
                </div>
                <div className="prose prose-sm max-w-none">
                    <ReactMarkdown remarkPlugins={[remarkGfm]}>{plan}</ReactMarkdown>
                </div>
            </div>

            <div className="flex flex-col sm:flex-row gap-3">
                <button
                    onClick={() => onApprove(true)}
                    className="flex-1 bg-green-600 hover:bg-green-700 text-white font-medium py-3 px-4 rounded-lg transition"
                >
                    ✅ Approve & Execute Deep Research (5–20+ steps)
                </button>
                <button
                    onClick={() => onApprove(false)}
                    className="flex-1 bg-gray-200 hover:bg-gray-300 text-gray-800 font-medium py-3 px-4 rounded-lg transition"
                >
                    ❌ Cancel
                </button>
            </div>
        </div>
    );
}