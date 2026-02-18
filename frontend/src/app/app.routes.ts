import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: '',
    redirectTo: '/dashboard',
    pathMatch: 'full'
  },
  {
    path: 'dashboard',
    loadComponent: () => import('./features/dashboard/dashboard.component').then(m => m.DashboardComponent)
  },
  {
    path: 'users',
    loadComponent: () => import('./features/users/user-list/user-list.component').then(m => m.UserListComponent)
  },
  {
    path: 'companies',
    loadComponent: () => import('./features/companies/company-list/company-list.component').then(m => m.CompanyListComponent)
  },
  {
    path: 'job-postings',
    loadComponent: () => import('./features/job-details/job-details-list/job-details-list.component').then(m => m.JobDetailsListComponent)
  },
  {
    path: 'applications',
    loadComponent: () => import('./features/applications/application-list/application-list.component').then(m => m.ApplicationListComponent)
  }
];
