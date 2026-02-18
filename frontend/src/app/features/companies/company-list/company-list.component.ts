import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatTableModule } from '@angular/material/table';
import { MatDialog, MatDialogModule } from '@angular/material/dialog';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { CompanyService, Company } from '../../../core/services/company.service';
import { CompanyFormComponent } from '../company-form/company-form.component';

@Component({
  selector: 'app-company-list',
  standalone: true,
  imports: [
    CommonModule,
    MatCardModule,
    MatButtonModule,
    MatTableModule,
    MatDialogModule,
    MatSnackBarModule
  ],
  templateUrl: './company-list.component.html',
  styleUrl: './company-list.component.css'
})
export class CompanyListComponent implements OnInit {
  companies: Company[] = [];
  displayedColumns: string[] = ['id', 'company_name', 'actions'];
  isLoading = false;

  constructor(
    private companyService: CompanyService,
    private dialog: MatDialog,
    private snackBar: MatSnackBar
  ) {}

  ngOnInit() {
    this.loadCompanies();
  }

  get hasCompanies(): boolean {
    return this.companies.length > 0;
  }

  get noCompaniesMessage(): string {
    return 'No companies found. Click "Add Company" to create one.';
  }

  loadCompanies() {
    this.isLoading = true;
    this.companyService.getCompanies().subscribe({
      next: (companies) => {
        this.companies = companies;
        this.isLoading = false;
      },
      error: (error) => {
        this.showError('Error loading companies');
        console.error('Error loading companies:', error);
        this.isLoading = false;
      }
    });
  }

  handleAddCompany() {
    this.openCompanyDialog(null);
  }

  handleEditCompany(company: Company) {
    this.openCompanyDialog(company);
  }

  handleDeleteCompany(company: Company) {
    const confirmMessage = this.getDeleteConfirmMessage(company);
    if (confirm(confirmMessage)) {
      this.deleteCompany(company);
    }
  }

  private openCompanyDialog(company: Company | null) {
    const dialogRef = this.dialog.open(CompanyFormComponent, {
      width: '500px',
      data: { company: company }
    });

    dialogRef.afterClosed().subscribe(result => {
      if (result) {
        this.loadCompanies();
      }
    });
  }

  private deleteCompany(company: Company) {
    this.companyService.deleteCompany(company.id!).subscribe({
      next: () => {
        this.showSuccess('Company deleted successfully');
        this.loadCompanies();
      },
      error: (error) => {
        this.showError('Error deleting company');
        console.error('Error deleting company:', error);
      }
    });
  }

  private getDeleteConfirmMessage(company: Company): string {
    return `Are you sure you want to delete ${company.company_name}?`;
  }

  private showSuccess(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }

  private showError(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }
}
