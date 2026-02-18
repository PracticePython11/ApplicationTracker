import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatTableModule } from '@angular/material/table';
import { MatChipsModule } from '@angular/material/chips';
import { MatDialog, MatDialogModule } from '@angular/material/dialog';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { ApplicationService, Application } from '../../../core/services/application.service';
import { ApplicationFormComponent } from '../application-form/application-form.component';

@Component({
  selector: 'app-application-list',
  standalone: true,
  imports: [
    CommonModule,
    MatCardModule,
    MatButtonModule,
    MatTableModule,
    MatChipsModule,
    MatDialogModule,
    MatSnackBarModule
  ],
  templateUrl: './application-list.component.html',
  styleUrl: './application-list.component.css'
})
export class ApplicationListComponent implements OnInit {
  applications: Application[] = [];
  displayedColumns: string[] = ['id', 'user_name', 'company', 'position', 'requisition_id', 'apply_date', 'status', 'actions'];
  isLoading = false;

  constructor(
    private applicationService: ApplicationService,
    private dialog: MatDialog,
    private snackBar: MatSnackBar
  ) {}

  ngOnInit() {
    this.loadApplications();
  }

  get hasApplications(): boolean {
    return this.applications.length > 0;
  }

  get noApplicationsMessage(): string {
    return 'No applications found. Click "Add Application" to create one.';
  }

  getStatusColor(status: string): string {
    const colors: { [key: string]: string } = {
      'Applied': 'primary',
      'In Progress': 'accent',
      'Rejected': 'warn'
    };
    return colors[status] || 'primary';
  }

  loadApplications() {
    this.isLoading = true;
    this.applicationService.getApplications().subscribe({
      next: (applications) => {
        this.applications = applications;
        this.isLoading = false;
      },
      error: (error) => {
        this.showError('Error loading applications');
        console.error('Error loading applications:', error);
        this.isLoading = false;
      }
    });
  }

  handleAddApplication() {
    this.openApplicationDialog(null);
  }

  handleEditApplication(application: Application) {
    this.openApplicationDialog(application);
  }

  handleDeleteApplication(application: Application) {
    const confirmMessage = this.getDeleteConfirmMessage(application);
    if (confirm(confirmMessage)) {
      this.deleteApplication(application);
    }
  }

  private openApplicationDialog(application: Application | null) {
    const dialogRef = this.dialog.open(ApplicationFormComponent, {
      width: '600px',
      data: { application: application }
    });

    dialogRef.afterClosed().subscribe(result => {
      if (result) {
        this.loadApplications();
      }
    });
  }

  private deleteApplication(application: Application) {
    this.applicationService.deleteApplication(application.id!).subscribe({
      next: () => {
        this.showSuccess('Application deleted successfully');
        this.loadApplications();
      },
      error: (error) => {
        this.showError('Error deleting application');
        console.error('Error deleting application:', error);
      }
    });
  }

  private getDeleteConfirmMessage(application: Application): string {
    return `Are you sure you want to delete application #${application.id}?`;
  }

  private showSuccess(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }

  private showError(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }
}
