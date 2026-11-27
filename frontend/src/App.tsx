import { FormEvent, useState } from 'react'

type Finding = { severity: string; title: string; description: string; file_path?: string; recommendation?: string; confidence?: number }
type Review = { risk_score: number; risk_level?: string; summary: string; findings: Finding[] }
type StatusResponse = { status: string; result?: Review; error?: string }

const API = 'http://localhost:8000'

export default function App() {
  const [repository, setRepository] = useState(''), [pullRequestNumber, setPullRequestNumber] = useState(''), [diff, setDiff] = useState('')
  const [busy, setBusy] = useState(false), [status, setStatus] = useState('Ready'), [error, setError] = useState(''), [review, setReview] = useState<Review | null>(null)

  async function poll(taskId: string) {
    for (;;) {
      const response = await fetch(`${API}/api/v1/reviews/${taskId}`)
      if (!response.ok) throw new Error(`Review status failed (${response.status})`)
      const data = await response.json() as StatusResponse
      setStatus(data.status)
      if (data.status === 'SUCCESS') { setReview(data.result ?? null); return }
      if (data.status === 'FAILURE') throw new Error(data.error ?? 'Review failed')
      await new Promise((resolve) => setTimeout(resolve, 1500))
    }
  }

  async function submit(event: FormEvent) {
    event.preventDefault(); setBusy(true); setError(''); setReview(null); setStatus('Queueing review…')
    try {
      const response = await fetch(`${API}/api/v1/reviews`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ repository, pull_request_number: Number(pullRequestNumber), diff }) })
      if (!response.ok) throw new Error(`Unable to queue review (${response.status})`)
      const queued = await response.json() as { task_id: string }
      await poll(queued.task_id)
    } catch (reason) { setStatus('Failed'); setError(reason instanceof Error ? reason.message : 'Unexpected error') } finally { setBusy(false) }
  }

  return <main className="shell">
    <header className="hero"><div><p className="eyebrow">ReviewIQ</p><h1>AI-powered code review &amp; risk intelligence</h1><p className="subtitle">Queue a pull request diff and get an actionable review with a transparent risk score.</p></div><span className={`status ${busy ? 'status-busy' : ''}`}>{status}</span></header>
    <section className="card"><h2>Start a review</h2><form onSubmit={submit}><div className="form-grid"><label>Repository<input required value={repository} onChange={(e) => setRepository(e.target.value)} placeholder="owner/repository" /></label><label>Pull request #<input required type="number" min="1" value={pullRequestNumber} onChange={(e) => setPullRequestNumber(e.target.value)} placeholder="42" /></label></div><label>Diff<textarea required value={diff} onChange={(e) => setDiff(e.target.value)} placeholder="Paste the unified diff to review…" rows={12} /></label><button disabled={busy} type="submit">{busy ? 'Reviewing…' : 'Run AI review'}</button></form>{error && <p className="error">{error}</p>}</section>
    {review && <section className="card result"><div className="result-header"><div><p className="eyebrow">Review complete</p><h2>Risk score</h2></div><strong className={review.risk_score >= 50 ? 'risk-high' : 'risk-low'}>{review.risk_score}/100</strong></div><p className="summary">{review.summary}</p><h3>Findings ({review.findings.length})</h3>{review.findings.length === 0 ? <p className="muted">No findings reported.</p> : <div className="findings">{review.findings.map((finding, index) => <article className="finding" key={`${finding.title}-${index}`}><div className="finding-heading"><span className={`severity severity-${finding.severity.toLowerCase()}`}>{finding.severity}</span><h4>{finding.title}</h4></div><p>{finding.description}</p>{finding.file_path && <small>{finding.file_path}</small>}{finding.recommendation && <p className="recommendation">Recommendation: {finding.recommendation}</p>}</article>)}</div>}</section>}
  </main>
}
