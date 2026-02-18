import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { ApiService } from './api.service';

export interface Application {
  id?: number;
  user_id: number;
  job_id: number;
  apply_date: string;
  salary_requested?: number;
  referral?: string;
  status: string;
  user?: {
    id: number;
    name: string;
  };
  job_details?: {
    id: number;
    requisition_id?: string;
    company_id: number;
    position: string;
    description?: string;
    salary_range?: string;
    company?: {
      id: number;
      company_name: string;
    };
  };
}

@Injectable({
  providedIn: 'root'
})
export class ApplicationService {
  constructor(private api: ApiService) {}

  getApplications(): Observable<Application[]> {
    return this.api.get<Application[]>('/applications');
  }

  getApplication(id: number): Observable<Application> {
    return this.api.get<Application>(`/applications/${id}`);
  }

  createApplication(application: Application): Observable<Application> {
    return this.api.post<Application>('/applications', application);
  }

  updateApplication(id: number, application: Application): Observable<Application> {
    return this.api.put<Application>(`/applications/${id}`, application);
  }

  deleteApplication(id: number): Observable<any> {
    return this.api.delete(`/applications/${id}`);
  }
}
