// src/App.js
import React, { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

function App() {
  const [step, setStep] = useState('input'); // 'input' | 'plan' | 'executing' | 'report' | 'error'
  const [query, setQuery] = useState('');
  const [plan, setPlan] = useState('');
  const [report, setReport] = useState('');
  const [error, setError] = useState('');

  const handleAnalyze = async () => {
    setError('');
    try {
      const res = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || 'Failed to generate plan');
      setPlan(data.plan_markdown);
      setStep('plan');
    } catch (err) {
      setError(err.message);
      setStep('error');
    }
  };

  const handleExecute = async (approved) => {
    if (!approved) {
      setStep('input');
      return;
    }

    setStep('executing');
    setError('');

    try {
      const res = await fetch('http://localhost:8000/execute', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ approved: true }),
      });
      const data = await res.json();

      if (data.status === 'completed') {
        setReport(data.report);
        setStep('report');
      } else if (data.status === 'error') {
        setError(data.message || 'Research failed');
        setStep('error');
      } else {
        setError('Research was cancelled');
        setStep('input');
      }
    } catch (err) {
      setError('Failed to execute research: ' + err.message);
      setStep('error');
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200">
        <div className="max-w-6xl mx-auto px-4 py-4">
          <h1 className="text-2xl font-bold text-gray-900 flex items-center gap-2">
            🏦 Financial Deep Research Agent
          </h1>
          <p className="text-sm text-gray-600 mt-1">
            AI-powered deep research for <span className="font-medium">IT</span> and <span className="font-medium">Pharma</span> sectors
          </p>
        </div>
      </header>

      <main className="py-8">
        {/* Step 1: Query Input */}
        {step === 'input' && (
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
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
              <button
                onClick={handleAnalyze}
                disabled={!query.trim()}
                className="mt-4 w-full bg-blue-600 hover:bg-blue-700 text-white font-medium py-3 px-4 rounded-lg disabled:opacity-50 disabled:cursor-not-allowed transition"
              >
                🔍 Generate Research Plan
              </button>
            </div>

            {error && (
              <div className="mt-4 bg-red-50 text-red-700 p-3 rounded border border-red-200">
                {error}
              </div>
            )}

            <div className="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
              {[
                "Analyze pharma R&D spending trends in 2025",
                "Compare TCS and Infosys cloud revenue mix",
                "Impact of AI on Indian IT services margins",
                "Sun Pharma vs Dr. Reddy's financial health"
              ].map((example, i) => (
                <button
                  key={i}
                  onClick={() => {
                    setQuery(example);
                  }}
                  className="text-left p-4 bg-gray-50 hover:bg-gray-100 border border-gray-200 rounded-lg text-sm text-gray-700"
                >
                  💡 {example}
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Step 2: Research Plan */}
        {step === 'plan' && (
          <div className="max-w-4xl mx-auto px-4">
            <div className="mb-6">
              <h2 className="text-lg font-semibold text-gray-800">Your Query</h2>
              <div className="mt-2 p-4 bg-gray-50 rounded-lg border border-gray-200">
                <p className="text-gray-700 italic">"{query}"</p>
              </div>
            </div>

            <div className="bg-blue-50 border border-blue-200 rounded-xl p-6 mb-8">
              <div className="flex items-center gap-2 mb-3">
                <span className="bg-blue-100 text-blue-800 text-xs px-2 py-1 rounded font-medium">
                  Research Plan
                </span>
              </div>
              <div className="prose prose-sm max-w-none">
                <ReactMarkdown remarkPlugins={[remarkGfm]}>{plan}</ReactMarkdown>
              </div>
            </div>

            <div className="flex flex-col sm:flex-row gap-3">
              <button
                onClick={() => handleExecute(true)}
                className="flex-1 bg-green-600 hover:bg-green-700 text-white font-medium py-3 px-4 rounded-lg transition"
              >
                ✅ Approve & Execute Deep Research
              </button>
              <button
                onClick={() => setStep('input')}
                className="flex-1 bg-gray-200 hover:bg-gray-300 text-gray-800 font-medium py-3 px-4 rounded-lg transition"
              >
                ❌ Cancel
              </button>
            </div>
          </div>
        )}

        {/* Step 3: Executing */}
        {step === 'executing' && (
          <div className="max-w-2xl mx-auto px-4 text-center">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-600 mb-4"></div>
            <h3 className="text-xl font-medium text-gray-800">Executing Deep Research...</h3>
            <p className="text-gray-600 mt-2">
              Performing multi-step analysis (5–20+ steps). This may take 10–30 seconds.
            </p>
            <div className="mt-6 text-sm text-gray-500">
              Gathering data from web, financial APIs, and SEC filings...
            </div>
          </div>
        )}

        {/* Step 4: Final Report */}
        {step === 'report' && (
          <div className="max-w-5xl mx-auto px-4">
            <div className="bg-white border border-gray-200 rounded-xl shadow-sm overflow-hidden">
              <div className="bg-gradient-to-r from-blue-600 to-blue-800 p-5">
                <h2 className="text-xl font-bold text-white">📄 Final Research Report</h2>
                <p className="text-blue-100 mt-1">Comprehensive analysis generated by deep research agent</p>
              </div>
              <div className="p-6 bg-white">
                <div className="prose prose-blue max-w-none">
                  <ReactMarkdown remarkPlugins={[remarkGfm]}>{report}</ReactMarkdown>
                </div>
              </div>
            </div>

            <div className="mt-8 text-center">
              <button
                onClick={() => {
                  setStep('input');
                  setQuery('');
                  setReport('');
                }}
                className="px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-medium rounded-lg transition"
              >
                🔄 Start New Research
              </button>
            </div>
          </div>
        )}

        {/* Error State */}
        {step === 'error' && (
          <div className="max-w-3xl mx-auto px-4">
            <div className="bg-red-50 border-l-4 border-red-500 p-4 rounded">
              <p className="text-red-700">{error}</p>
            </div>
            <button
              onClick={() => setStep('input')}
              className="mt-4 px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
            >
              Try Again
            </button>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;