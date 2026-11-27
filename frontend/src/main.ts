import { bootstrapApplication } from '@angular/platform-browser';
import { Component, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient, provideHttpClient } from '@angular/common/http';

type Finding = { severity: string; title: string; description: string; file_path: string; recommendation: string; confidence: number };
type Review = { risk_score: number; risk_level: string; summary: string; findings: Finding[] };

@Component({
  selector: 'app-root', standalone: true, imports: [CommonModule, FormsModule],
  template: `
    <main>
      <header><p class="eyebrow">ReviewIQ</p><h1>Intelligent code review.</h1><p>Submit a Pull Request diff and inspect evidence-backed AI findings.</p></header>
      <section class="card">
        <div class="section-head"><div><h2>Start a review</h2><p>Use a small diff for the first local test.</p></div><span class="status-pill" [class.active]="busy">{{ busy ? 'Review running' : 'Ready' }}</span></div>
        <label>Repository<input [(ngModel)]="repository" placeholder="owner/repository"></label>
        <label>Pull Request number<input type="number" [(ngModel)]="pullRequestNumber" min="1"></label>
        <label>Diff<textarea [(ngModel)]="diff" rows="10" placeholder="Paste a unified diff here..."></textarea></label>
        <button (click)="startReview()" [disabled]="busy || !diff.trim()">{{ busy ? 'Reviewing...' : 'Start review' }}</button>
        <p class="error" *ngIf="error">{{ error }}</p>
      </section>
      <section class="card" *ngIf="review as result">
        <div class="section-head"><div><h2>Review result</h2><p>{{ result.summary }}</p></div><div class="risk" [class.high]="result.risk_score >= 50"><strong>{{ result.risk_score }}/100</strong><span>{{ result.risk_level }} risk</span></div></div>
        <h3>Findings ({{ result.findings.length }})</h3>
        <article class="finding" *ngFor="let finding of result.findings"><div><strong>{{ finding.title }}</strong><span class="severity">{{ finding.severity }}</span></div><p>{{ finding.description }}</p><small>{{ finding.file_path }} · confidence {{ finding.confidence }}</small><p><b>Recommendation:</b> {{ finding.recommendation }}</p></article>
      </section>
    </main>
  `, styles: []
})
class AppComponent {
  private http = inject(HttpClient);
  repository = 'owner/repository'; pullRequestNumber = 1; diff = ''; busy = false; error = ''; review: Review | null = null;
  startReview() {
    this.busy = true; this.error = ''; this.review = null;
    this.http.post<{ task_id: string }>('http://localhost:8000/api/v1/reviews', { repository_full_name: this.repository, pull_request_number: this.pullRequestNumber, diff: this.diff }).subscribe({
      next: queued => this.poll(queued.task_id), error: () => { this.busy = false; this.error = 'Could not queue the review. Is the backend running?'; }
    });
  }
  private poll(taskId: string) {
    this.http.get<{ status: string; result: { review: Review } }>(`http://localhost:8000/api/v1/reviews/${taskId}`).subscribe({
      next: response => { if (response.status === 'SUCCESS' && response.result?.review) { this.review = response.result.review; this.busy = false; } else { setTimeout(() => this.poll(taskId), 1500); } },
      error: () => { this.busy = false; this.error = 'Could not read review status.'; }
    });
  }
}

bootstrapApplication(AppComponent, { providers: [provideHttpClient()] });

