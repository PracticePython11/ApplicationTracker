import { Component, Inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from '@angular/forms';
import { MatDialogRef, MAT_DIALOG_DATA, MatDialogModule } from '@angular/material/dialog';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatButtonModule } from '@angular/material/button';
import { MatSnackBar, MatSnackBarModule } from '@angular/material/snack-bar';
import { UserService, User } from '../../../core/services/user.service';

@Component({
  selector: 'app-user-form',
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
  templateUrl: './user-form.component.html',
  styleUrl: './user-form.component.css'
})
export class UserFormComponent {
  userForm: FormGroup;
  isEditMode: boolean;

  constructor(
    private fb: FormBuilder,
    private userService: UserService,
    private dialogRef: MatDialogRef<UserFormComponent>,
    private snackBar: MatSnackBar,
    @Inject(MAT_DIALOG_DATA) public data: { user: User | null }
  ) {
    this.isEditMode = !!data.user;
    this.userForm = this.createForm();
  }

  get dialogTitle(): string {
    return this.isEditMode ? 'Edit User' : 'Add User';
  }

  get submitButtonText(): string {
    return this.isEditMode ? 'Update' : 'Create';
  }

  get isFormValid(): boolean {
    return this.userForm.valid;
  }

  get nameControl() {
    return this.userForm.get('name');
  }

  get hasRequiredError(): boolean {
    return this.nameControl?.hasError('required') ?? false;
  }

  get hasMinLengthError(): boolean {
    return this.nameControl?.hasError('minlength') ?? false;
  }

  get requiredErrorMessage(): string {
    return 'Name is required';
  }

  get minLengthErrorMessage(): string {
    return 'Name must be at least 2 characters';
  }

  handleSubmit() {
    if (this.isFormValid) {
      const userData: User = this.userForm.value;
      
      if (this.isEditMode) {
        this.updateUser(userData);
      } else {
        this.createUser(userData);
      }
    }
  }

  handleCancel() {
    this.dialogRef.close(false);
  }

  private createForm(): FormGroup {
    return this.fb.group({
      name: [this.data.user?.name || '', [Validators.required, Validators.minLength(2)]]
    });
  }

  private createUser(userData: User) {
    this.userService.createUser(userData).subscribe({
      next: () => {
        this.showSuccess('User created successfully');
        this.closeDialog(true);
      },
      error: (error) => {
        this.showError('Error creating user');
        console.error('Error creating user:', error);
      }
    });
  }

  private updateUser(userData: User) {
    this.userService.updateUser(this.data.user!.id!, userData).subscribe({
      next: () => {
        this.showSuccess('User updated successfully');
        this.closeDialog(true);
      },
      error: (error) => {
        this.showError('Error updating user');
        console.error('Error updating user:', error);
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
