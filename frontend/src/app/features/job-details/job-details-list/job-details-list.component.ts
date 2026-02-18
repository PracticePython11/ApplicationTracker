import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatTableModule } from '@angular/material/table';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatDialog, MatDialogModule } from '@angular/material/dialog';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { JobDetailsService, JobDetails } from '../../../core/services/job-details.service';
import { JobDetailsFormComponent } from '../job-details-form/job-details-form.component';

@Component({
  selector: 'app-job-details-list',
  standalone: true,
  imports: [
    CommonModule,
    MatTableModule,
    MatButtonModule,
    MatIconModule,
    MatDialogModule,
    MatSnackBarModule
  ],
  templateUrl: './job-details-list.component.html',
  styleUrl: './job-details-list.component.css'
})
export class JobDetailsListComponent implements OnInit {
  jobDetails: JobDetails[] = [];
  displayedColumns: string[] = ['company', 'requisition_id', 'position', 'salary_range', 'actions'];

  constructor(
    private jobDetailsService: JobDetailsService,
    private dialog: MatDialog,
    private snackBar: MatSnackBar
  ) {}

  ngOnInit() {
    this.loadJobDetails();
  }

  loadJobDetails() {
    this.jobDetailsService.getJobDetails().subscribe({
      next: (data) => {
        this.jobDetails = data;
      },
      error: (error) => {
        console.error('Error loading job details:', error);
        this.showError('Error loading job details');
      }
    });
  }

  openAddDialog() {
    const dialogRef = this.dialog.open(JobDetailsFormComponent, {
      width: '500px',
      data: { jobDetails: null }
    });

    dialogRef.afterClosed().subscribe(result => {
      if (result) {
        this.loadJobDetails();
      }
    });
  }

  openEditDialog(jobDetails: JobDetails) {
    const dialogRef = this.dialog.open(JobDetailsFormComponent, {
      width: '500px',
      data: { jobDetails }
    });

    dialogRef.afterClosed().subscribe(result => {
      if (result) {
        this.loadJobDetails();
      }
    });
  }

  deleteJobDetails(id: number) {
    if (confirm('Are you sure you want to delete this job posting?')) {
      this.jobDetailsService.deleteJobDetail(id).subscribe({
        next: () => {
          this.showSuccess('Job details deleted successfully');
          this.loadJobDetails();
        },
        error: (error) => {
          console.error('Error deleting job details:', error);
          this.showError('Error deleting job details');
        }
      });
    }
  }

  private showSuccess(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }

  private showError(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }
}
