import { Component, Inject, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from '@angular/forms';
import { MatDialogRef, MAT_DIALOG_DATA, MatDialogModule } from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatButtonModule } from '@angular/material/button';
import { MatSelectModule } from '@angular/material/select';
import { MatDatepickerModule } from '@angular/material/datepicker';
import { MatNativeDateModule } from '@angular/material/core';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { ApplicationService, Application } from '../../../core/services/application.service';
import { UserService, User } from '../../../core/services/user.service';
import { JobDetailsService, JobDetails } from '../../../core/services/job-details.service';
import { forkJoin } from 'rxjs';

@Component({
  selector: 'app-application-form',
  standalone: true,
  imports: [
    CommonModule,
    ReactiveFormsModule,
    MatDialogModule,
    MatFormFieldModule,
    MatInputModule,
    MatButtonModule,
    MatSelectModule,
    MatDatepickerModule,
    MatNativeDateModule,
    MatSnackBarModule
  ],
  templateUrl: './application-form.component.html',
  styleUrl: './application-form.component.css'
})
export class ApplicationFormComponent implements OnInit {
  applicationForm: FormGroup;
  isEditMode: boolean;
  users: User[] = [];
  jobDetails: JobDetails[] = [];
  statusOptions = ['Applied', 'In Progress', 'Rejected'];

  constructor(
    private fb: FormBuilder,
    private applicationService: ApplicationService,
    private userService: UserService,
    private jobDetailsService: JobDetailsService,
    private dialogRef: MatDialogRef<ApplicationFormComponent>,
    private snackBar: MatSnackBar,
    @Inject(MAT_DIALOG_DATA) public data: { application: Application | null }
  ) {
    this.isEditMode = !!data.application;
    this.applicationForm = this.createForm();
  }

  ngOnInit() {
    // Load both users and job details, then populate form if in edit mode
    forkJoin({
      users: this.userService.getUsers(),
      jobDetails: this.jobDetailsService.getJobDetails()
    }).subscribe({
      next: (result) => {
        this.users = result.users;
        this.jobDetails = result.jobDetails;
        
        // If in edit mode, populate the form after data is loaded
        if (this.isEditMode && this.data.application) {
          this.populateForm();
        }
      },
      error: (error) => {
        console.error('Error loading data:', error);
        this.showError('Error loading form data');
      }
    });
  }

  private populateForm() {
    const app = this.data.application;
    if (app) {
      this.applicationForm.patchValue({
        user_id: app.user_id,
        job_id: app.job_id,
        apply_date: app.apply_date ? new Date(app.apply_date) : new Date(),
        salary_requested: app.salary_requested || '',
        referral: app.referral || '',
        status: app.status || 'Applied'
      });
    }
  }

  get dialogTitle(): string {
    return this.isEditMode ? 'Edit Application' : 'Add Application';
  }

  get submitButtonText(): string {
    return this.isEditMode ? 'Update' : 'Create';
  }

  get isFormValid(): boolean {
    return this.applicationForm.valid;
  }

  handleSubmit() {
    if (this.isFormValid) {
      const applicationData: Application = this.formatApplicationData();
      
      if (this.isEditMode) {
        this.updateApplication(applicationData);
      } else {
        this.createApplication(applicationData);
      }
    }
  }

  handleCancel() {
    this.dialogRef.close(false);
  }

  private createForm(): FormGroup {
    const app = this.data.application;
    return this.fb.group({
      user_id: [app?.user_id || '', [Validators.required]],
      job_id: [app?.job_id || '', [Validators.required]],
      apply_date: [app?.apply_date ? new Date(app.apply_date) : new Date(), [Validators.required]],
      salary_requested: [app?.salary_requested || '', [Validators.min(0)]],
      referral: [app?.referral || ''],
      status: [app?.status || 'Applied', [Validators.required]]
    });
  }

  private formatApplicationData(): Application {
    const formValue = this.applicationForm.value;
    const data: any = {
      user_id: formValue.user_id,
      job_id: formValue.job_id,
      apply_date: this.formatDate(formValue.apply_date),
      status: formValue.status,
      referral: formValue.referral || null
    };
    
    // Only include salary_requested if it has a value
    if (formValue.salary_requested && formValue.salary_requested !== '') {
      data.salary_requested = Number(formValue.salary_requested);
    }
    
    return data;
  }

  private formatDate(date: Date | string): string {
    // If it's already a string, return it
    if (typeof date === 'string') {
      return date;
    }
    
    // If it's a Date object, format it
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}-${month}-${day}`;
  }

  private createApplication(applicationData: Application) {
    this.applicationService.createApplication(applicationData).subscribe({
      next: () => {
        this.showSuccess('Application created successfully');
        this.closeDialog(true);
      },
      error: (error) => {
        this.showError('Error creating application');
        console.error('Error creating application:', error);
      }
    });
  }

  private updateApplication(applicationData: Application) {
    console.log('Updating application with data:', applicationData);
    this.applicationService.updateApplication(this.data.application!.id!, applicationData).subscribe({
      next: (response) => {
        console.log('Update response:', response);
        this.showSuccess('Application updated successfully');
        this.closeDialog(true);
      },
      error: (error) => {
        console.error('Update error:', error);
        this.showError('Error updating application');
        console.error('Error updating application:', error);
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
