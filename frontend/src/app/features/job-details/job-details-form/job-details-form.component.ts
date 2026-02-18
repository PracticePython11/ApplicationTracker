import { Component, Inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from '@angular/forms';
import { MatDialogRef, MAT_DIALOG_DATA, MatDialogModule } from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatButtonModule } from '@angular/material/button';
import { MatSelectModule } from '@angular/material/select';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { JobDetailsService, JobDetails } from '../../../core/services/job-details.service';
import { CompanyService, Company } from '../../../core/services/company.service';

@Component({
  selector: 'app-job-details-form',
  standalone: true,
  imports: [
    CommonModule,
    ReactiveFormsModule,
    MatDialogModule,
    MatFormFieldModule,
    MatInputModule,
    MatButtonModule,
    MatSelectModule,
    MatSnackBarModule
  ],
  templateUrl: './job-details-form.component.html',
  styleUrl: './job-details-form.component.css'
})
export class JobDetailsFormComponent implements OnInit {
  jobDetailsForm: FormGroup;
  isEditMode: boolean;
  companies: Company[] = [];

  constructor(
    private fb: FormBuilder,
    private jobDetailsService: JobDetailsService,
    private companyService: CompanyService,
    private dialogRef: MatDialogRef<JobDetailsFormComponent>,
    private snackBar: MatSnackBar,
    @Inject(MAT_DIALOG_DATA) public data: { jobDetails: JobDetails | null }
  ) {
    this.isEditMode = !!data.jobDetails;
    this.jobDetailsForm = this.createForm();
  }

  ngOnInit() {
    this.loadCompanies();
  }

  get dialogTitle(): string {
    return this.isEditMode ? 'Edit Job Details' : 'Add Job Details';
  }

  get submitButtonText(): string {
    return this.isEditMode ? 'Update' : 'Create';
  }

  get isFormValid(): boolean {
    return this.jobDetailsForm.valid;
  }

  handleSubmit() {
    if (this.isFormValid) {
      const jobDetailsData: JobDetails = this.jobDetailsForm.value;
      
      if (this.isEditMode) {
        this.updateJobDetails(jobDetailsData);
      } else {
        this.createJobDetails(jobDetailsData);
      }
    }
  }

  handleCancel() {
    this.dialogRef.close(false);
  }

  private loadCompanies() {
    this.companyService.getCompanies().subscribe({
      next: (companies) => {
        this.companies = companies;
      },
      error: (error) => {
        console.error('Error loading companies:', error);
      }
    });
  }

  private createForm(): FormGroup {
    const job = this.data.jobDetails;
    return this.fb.group({
      company_id: [job?.company_id || '', [Validators.required]],
      requisition_id: [job?.requisition_id || ''],
      position: [job?.position || '', [Validators.required, Validators.minLength(2)]],
      description: [job?.description || ''],
      salary_range: [job?.salary_range || '']
    });
  }

  private createJobDetails(jobDetailsData: JobDetails) {
    this.jobDetailsService.createJobDetail(jobDetailsData).subscribe({
      next: () => {
        this.showSuccess('Job details created successfully');
        this.closeDialog(true);
      },
      error: (error) => {
        this.showError('Error creating job details');
        console.error('Error creating job details:', error);
      }
    });
  }

  private updateJobDetails(jobDetailsData: JobDetails) {
    this.jobDetailsService.updateJobDetail(this.data.jobDetails!.id!, jobDetailsData).subscribe({
      next: () => {
        this.showSuccess('Job details updated successfully');
        this.closeDialog(true);
      },
      error: (error) => {
        this.showError('Error updating job details');
        console.error('Error updating job details:', error);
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
