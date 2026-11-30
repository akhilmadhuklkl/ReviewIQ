import { FormEvent, useEffect, useState } from 'react'

type Finding = { severity: string; title: string; description: string; file_path?: string; evidence?: string; recommendation?: string; confidence?: number }
type SpecialistFinding = Finding & { category: string }
type Verification = { verified: boolean; confidence: number; reason: string; finding: SpecialistFinding }
type Review = { risk_score: number; risk_level?: string; summary: string; findings: Finding[] }
type StatusResponse = { status: string; result?: Review & { specialist_findings?: SpecialistFinding[]; static_findings?: Finding[]; verification?: Verification[] }; error?: string }
type Repository = { full_name: string; private: boolean }
type PullRequest = { number: number; title: string; state: string }

const API = import.meta.env.DEV ? 'http://127.0.0.1:18001' : (import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000')

export default function App() {
  const [repository, setRepository] = useState(''), [pullRequestNumber, setPullRequestNumber] = useState(''), [diff, setDiff] = useState('')
  const [busy, setBusy] = useState(false), [status, setStatus] = useState('Ready'), [error, setError] = useState(''), [review, setReview] = useState<StatusResponse['result'] | null>(null)
  const [repositories, setRepositories] = useState<Repository[]>([]), [pullRequests, setPullRequests] = useState<PullRequest[]>([])
  const [authenticated, setAuthenticated] = useState(false), [loadingGitHub, setLoadingGitHub] = useState(false)
  const [backendStatus, setBackendStatus] = useState('Checking backend…')

  async function connectGitHub() {
    window.location.href = `${API}/auth/github/login`
  }

  async function runDemo() {
    setBusy(true); setError(''); setStatus('Running demo review…'); setReview(null)
    try {
      const response = await fetch(`${API}/api/v1/demo/review`, { method: 'POST' })
      if (!response.ok) throw new Error(`Demo review failed (${response.status})`)
      const data = await response.json() as StatusResponse & { repository?: string; pull_request_number?: number }
      setRepository(data.repository ?? 'demo/reviewiq-sample'); setPullRequestNumber(String(data.pull_request_number ?? 42)); setReview(data.result ?? null); setStatus('SUCCESS')
    } catch (reason) { setStatus('Failed'); setError(reason instanceof Error ? reason.message : 'Demo review failed') } finally { setBusy(false) }
  }

  async function loadRepositories() {
    setLoadingGitHub(true); setError('')
    try {
      const response = await fetch(`${API}/api/v1/github/repositories`, { credentials: 'include' })
      if (response.status === 401) throw new Error('Connect GitHub before loading repositories')
      if (!response.ok) throw new Error(`Unable to load repositories (${response.status})`)
      const data = await response.json() as { items: Repository[] }
      setRepositories(data.items); setAuthenticated(true)
    } catch (reason) { setError(reason instanceof Error ? reason.message : 'Unable to load repositories') } finally { setLoadingGitHub(false) }
  }

  useEffect(() => {
    void fetch(`${API}/ready`).then(async (response) => {
      const data = await response.json() as { status?: string }
      setBackendStatus(data.status === 'ready' ? 'Backend ready' : 'Backend degraded')
    }).catch(() => setBackendStatus('Backend unavailable'))
    if (new URLSearchParams(window.location.search).get('github') === 'connected') {
      window.history.replaceState({}, '', window.location.pathname)
      void loadRepositories()
    }
    if (new URLSearchParams(window.location.search).get('demo') === '1') void runDemo()
  }, [])

  async function selectRepository(value: string) {
    setRepository(value); setPullRequests([]); setPullRequestNumber('')
    if (!value) return
    try {
      const [owner, repo] = value.split('/')
      const response = await fetch(`${API}/api/v1/github/repositories/${owner}/${repo}/pull-requests`, { credentials: 'include' })
      if (!response.ok) throw new Error(`Unable to load pull requests (${response.status})`)
      const data = await response.json() as { items: PullRequest[] }
      setPullRequests(data.items)
    } catch (reason) { setError(reason instanceof Error ? reason.message : 'Unable to load pull requests') }
  }

  async function loadDiff() {
    if (!repository || !pullRequestNumber) return
    try {
      const [owner, repo] = repository.split('/')
      setError(''); setStatus('Loading pull request diff…')
      const response = await fetch(`${API}/api/v1/github/repositories/${owner}/${repo}/pull-requests/${pullRequestNumber}/diff`, { credentials: 'include' })
      if (!response.ok) throw new Error(`Unable to load pull request diff (${response.status})`)
      const data = await response.json() as { diff: string }
      setDiff(data.diff); setStatus('Ready')
    } catch (reason) { setError(reason instanceof Error ? reason.message : 'Unable to load pull request diff'); setStatus('Ready') }
  }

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

  return <main className="shell" aria-busy={busy}>
    <header className="hero"><div><p className="eyebrow">ReviewIQ</p><h1>AI-powered code review &amp; risk intelligence</h1><p className="subtitle">Queue a pull request diff and get an actionable review with a transparent risk score.</p></div><div><span className={`status ${busy ? 'status-busy' : ''}`} role="status" aria-live="polite">{status}</span><span className="backend-status" role="status">{backendStatus}</span><button type="button" className="header-button" onClick={connectGitHub}>Connect GitHub</button></div></header>
    <section className="card"><div className="section-head"><div><h2>Start a review</h2><p className="muted">Connect GitHub to choose an authorized repository and open pull request.</p></div><button type="button" onClick={loadRepositories} disabled={loadingGitHub}>{loadingGitHub ? 'Loading…' : authenticated ? 'Refresh repositories' : 'Load repositories'}</button></div><form onSubmit={submit}><div className="form-grid"><label htmlFor="repository">Repository<select id="repository" required value={repository} onChange={(e) => void selectRepository(e.target.value)}><option value="">Select a repository</option>{repositories.map((item) => <option key={item.full_name} value={item.full_name}>{item.full_name}{item.private ? ' (private)' : ''}</option>)}</select></label><label htmlFor="pull-request">Pull request #{pullRequests.length > 0 ? <select id="pull-request" required value={pullRequestNumber} onChange={(e) => setPullRequestNumber(e.target.value)}><option value="">Select a PR</option>{pullRequests.map((item) => <option key={item.number} value={item.number}>#{item.number} — {item.title}</option>)}</select> : <input id="pull-request" required type="number" min="1" value={pullRequestNumber} onChange={(e) => setPullRequestNumber(e.target.value)} placeholder="42" />}</label></div><div className="diff-head"><label htmlFor="diff">Diff<textarea id="diff" required value={diff} onChange={(e) => setDiff(e.target.value)} placeholder="Load the selected pull request diff…" rows={12} /></label><button type="button" onClick={loadDiff} disabled={!repository || !pullRequestNumber}>Load PR diff</button></div><button disabled={busy} type="submit">{busy ? 'Reviewing…' : 'Run AI review'}</button></form>{error && <p className="error" role="alert" aria-live="assertive">{error}</p>}</section>
    {review && <section className="card result"><div className="result-header"><div><p className="eyebrow">Review complete</p><h2>Risk score</h2></div><strong className={review.risk_score >= 50 ? 'risk-high' : 'risk-low'}>{review.risk_score}/100</strong></div><p className="summary">{review.summary}</p><h3>Findings ({review.findings.length})</h3>{review.findings.length === 0 ? <p className="muted">No findings reported.</p> : <div className="findings">{review.findings.map((finding, index) => <article className="finding" key={`${finding.title}-${index}`}><div className="finding-heading"><span className={`severity severity-${finding.severity.toLowerCase()}`}>{finding.severity}</span><h4>{finding.title}</h4></div><p>{finding.description}</p>{finding.file_path && <small>{finding.file_path}</small>}{finding.evidence && <p className="evidence">Evidence: {finding.evidence}</p>}{finding.recommendation && <p className="recommendation">Recommendation: {finding.recommendation}</p>}</article>)}</div>} {(review.specialist_findings?.length || review.static_findings?.length) ? <><h3>Specialist analysis</h3><div className="analysis-grid">{review.specialist_findings?.map((finding, index) => <article className="finding specialist" key={`specialist-${index}`}><div className="finding-heading"><span className="badge">{finding.category}</span><span className={`severity severity-${finding.severity.toLowerCase()}`}>{finding.severity}</span><h4>{finding.title}</h4></div><p>{finding.description}</p><p className="evidence">Evidence: {finding.evidence}</p><p className="recommendation">Recommendation: {finding.recommendation}</p></article>)}{review.static_findings?.map((finding, index) => <article className="finding specialist" key={`static-${index}`}><div className="finding-heading"><span className="badge">static</span><span className={`severity severity-${finding.severity.toLowerCase()}`}>{finding.severity}</span><h4>{finding.title}</h4></div><p>{finding.description}</p><small>{finding.file_path}</small><p className="evidence">Evidence: {finding.evidence}</p></article>)}</div></> : null} {review.verification?.length ? <p className="verification-note">{review.verification.filter((item) => item.verified).length} specialist findings verified.</p> : null}</section>}
  </main>
}
