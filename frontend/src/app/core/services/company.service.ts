import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { ApiService } from './api.service';

export interface Company {
  id?: number;
  company_name: string;
}

@Injectable({
  providedIn: 'root'
})
export class CompanyService {
  constructor(private api: ApiService) {}

  getCompanies(): Observable<Company[]> {
    return this.api.get<Company[]>('/companies');
  }

  getCompany(id: number): Observable<Company> {
    return this.api.get<Company>(`/companies/${id}`);
  }

  createCompany(company: Company): Observable<Company> {
    return this.api.post<Company>('/companies', company);
  }

  updateCompany(id: number, company: Company): Observable<Company> {
    return this.api.put<Company>(`/companies/${id}`, company);
  }

  deleteCompany(id: number): Observable<any> {
    return this.api.delete(`/companies/${id}`);
  }
}
