import { bootstrapApplication } from '@angular/platform-browser';
import { Component, inject } from '@angular/core';
import { HttpClient, provideHttpClient } from '@angular/common/http';

@Component({
  selector: 'app-root',
  standalone: true,
  template: `
    <main>
      <header><p class="eyebrow">ReviewIQ</p><h1>Intelligent code review.</h1><p>Review Pull Requests with evidence-backed AI findings and risk insight.</p></header>
      <section class="card"><h2>Project setup</h2><p>Frontend scaffold is ready. The API status below confirms the local backend connection.</p><button (click)="checkApi()">Check API</button><p class="status">{{ status }}</p></section>
    </main>
  `,
  styles: []
})
class AppComponent {
  private http = inject(HttpClient);
  status = 'Not checked';
  checkApi() { this.http.get<{ status: string }>('http://localhost:8000/health').subscribe({ next: value => this.status = value.status, error: () => this.status = 'API unavailable' }); }
}

bootstrapApplication(AppComponent, { providers: [provideHttpClient()] });

