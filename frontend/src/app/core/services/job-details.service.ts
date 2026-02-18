import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { ApiService } from './api.service';

export interface JobDetails {
  id?: number;
  requisition_id?: string;
  company_id: number;
  position: string;
  description?: string;
  salary_range?: string;
  company?: {
    id: number;
    company_name: string;
  };
}

@Injectable({
  providedIn: 'root'
})
export class JobDetailsService {
  constructor(private api: ApiService) {}

  getJobDetails(): Observable<JobDetails[]> {
    return this.api.get<JobDetails[]>('/job-details');
  }

  getJobDetail(id: number): Observable<JobDetails> {
    return this.api.get<JobDetails>(`/job-details/${id}`);
  }

  createJobDetail(jobDetail: JobDetails): Observable<JobDetails> {
    return this.api.post<JobDetails>('/job-details', jobDetail);
  }

  updateJobDetail(id: number, jobDetail: JobDetails): Observable<JobDetails> {
    return this.api.put<JobDetails>(`/job-details/${id}`, jobDetail);
  }

  deleteJobDetail(id: number): Observable<any> {
    return this.api.delete(`/job-details/${id}`);
  }
}
