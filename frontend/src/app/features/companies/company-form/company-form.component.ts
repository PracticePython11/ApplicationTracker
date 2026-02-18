import { Component, Inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from '@angular/forms';
import { MatDialogRef, MAT_DIALOG_DATA, MatDialogModule } from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatButtonModule } from '@angular/material/button';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { CompanyService, Company } from '../../../core/services/company.service';

@Component({
  selector: 'app-company-form',
  standalone: true,
  imports: [
    CommonModule,
    ReactiveFormsModule,
    MatDialogModule,
    MatFormFieldModule,
    MatInputModule,
    MatButtonModule,
    MatSnackBarModule
  ],
  templateUrl: './company-form.component.html',
  styleUrl: './company-form.component.css'
})
export class CompanyFormComponent {
  companyForm: FormGroup;
  isEditMode: boolean;

  constructor(
    private fb: FormBuilder,
    private companyService: CompanyService,
    private dialogRef: MatDialogRef<CompanyFormComponent>,
    private snackBar: MatSnackBar,
    @Inject(MAT_DIALOG_DATA) public data: { company: Company | null }
  ) {
    this.isEditMode = !!data.company;
    this.companyForm = this.createForm();
  }

  get dialogTitle(): string {
    return this.isEditMode ? 'Edit Company' : 'Add Company';
  }

  get submitButtonText(): string {
    return this.isEditMode ? 'Update' : 'Create';
  }

  get isFormValid(): boolean {
    return this.companyForm.valid;
  }

  handleSubmit() {
    if (this.isFormValid) {
      const companyData: Company = this.companyForm.value;
      
      if (this.isEditMode) {
        this.updateCompany(companyData);
      } else {
        this.createCompany(companyData);
      }
    }
  }

  handleCancel() {
    this.dialogRef.close(false);
  }

  private createForm(): FormGroup {
    const company = this.data.company;
    return this.fb.group({
      company_name: [company?.company_name || '', [Validators.required, Validators.minLength(2)]]
    });
  }

  private createCompany(companyData: Company) {
    this.companyService.createCompany(companyData).subscribe({
      next: () => {
        this.showSuccess('Company created successfully');
        this.closeDialog(true);
      },
      error: (error) => {
        this.showError('Error creating company');
        console.error('Error creating company:', error);
      }
    });
  }

  private updateCompany(companyData: Company) {
    this.companyService.updateCompany(this.data.company!.id!, companyData).subscribe({
      next: () => {
        this.showSuccess('Company updated successfully');
        this.closeDialog(true);
      },
      error: (error) => {
        this.showError('Error updating company');
        console.error('Error updating company:', error);
      }
    });
  }

  private showSuccess(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }

  private showError(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }

  private closeDialog(result: boolean) {
    this.dialogRef.close(result);
  }
}
