import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatCardModule } from '@angular/material/card';
import { MatButtonModule } from '@angular/material/button';
import { MatTableModule } from '@angular/material/table';
import { MatDialog, MatDialogModule } from '@angular/material/dialog';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { UserService, User } from '../../../core/services/user.service';
import { UserFormComponent } from '../user-form/user-form.component';

@Component({
  selector: 'app-user-list',
  standalone: true,
  imports: [
    CommonModule, 
    MatCardModule, 
    MatButtonModule, 
    MatTableModule,
    MatDialogModule,
    MatSnackBarModule
  ],
  templateUrl: './user-list.component.html',
  styleUrl: './user-list.component.css'
})
export class UserListComponent implements OnInit {
  users: User[] = [];
  displayedColumns: string[] = ['id', 'name', 'actions'];
  isLoading = false;

  constructor(
    private userService: UserService,
    private dialog: MatDialog,
    private snackBar: MatSnackBar
  ) {}

  ngOnInit() {
    this.loadUsers();
  }

  get hasUsers(): boolean {
    return this.users.length > 0;
  }

  get noUsersMessage(): string {
    return 'No users found. Click "Add User" to create one.';
  }

  loadUsers() {
    this.isLoading = true;
    this.userService.getUsers().subscribe({
      next: (users) => {
        this.users = users;
        this.isLoading = false;
      },
      error: (error) => {
        this.showError('Error loading users');
        console.error('Error loading users:', error);
        this.isLoading = false;
      }
    });
  }

  handleAddUser() {
    this.openUserDialog(null);
  }

  handleEditUser(user: User) {
    this.openUserDialog(user);
  }

  handleDeleteUser(user: User) {
    const confirmMessage = this.getDeleteConfirmMessage(user);
    if (confirm(confirmMessage)) {
      this.deleteUser(user);
    }
  }

  private openUserDialog(user: User | null) {
    const dialogRef = this.dialog.open(UserFormComponent, {
      width: '400px',
      data: { user: user }
    });

    dialogRef.afterClosed().subscribe(result => {
      if (result) {
        this.loadUsers();
      }
    });
  }

  private deleteUser(user: User) {
    this.userService.deleteUser(user.id!).subscribe({
      next: () => {
        this.showSuccess('User deleted successfully');
        this.loadUsers();
      },
      error: (error) => {
        this.showError('Error deleting user');
        console.error('Error deleting user:', error);
      }
    });
  }

  private getDeleteConfirmMessage(user: User): string {
    return `Are you sure you want to delete ${user.name}?`;
  }

  private showSuccess(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }

  private showError(message: string) {
    this.snackBar.open(message, 'Close', { duration: 3000 });
  }
}
