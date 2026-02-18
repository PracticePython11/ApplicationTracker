# Frontend Setup Guide

## Prerequisites

Make sure you have Node.js 20+ installed. Check your version:
```bash
node --version
```

If you need to install/update Node.js on WSL, use nvm:
```bash
# Install nvm (if not already installed)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
source ~/.bashrc

# Install Node.js 20
nvm install 20
nvm use 20
```

## Installation Steps

### 1. Navigate to Frontend Directory
```bash
cd ~/application_tracker/frontend
```

### 2. Install Dependencies
```bash
npm install
```

This will install:
- Angular 18
- Angular Material
- All required dependencies

### 3. Start Development Server
```bash
npm start
```

Or use the Angular CLI directly:
```bash
ng serve
```

The application will be available at: **http://localhost:4200**

### 4. Build for Production
```bash
npm run build
```

The build artifacts will be stored in the `dist/` directory.

## Backend Connection

The frontend is configured to connect to the backend API at `http://localhost:8000/api`.

Make sure the backend is running:
```bash
# Check backend status
docker compose ps

# If not running, start it
docker compose up -d backend postgres
```

## Available Routes

- `/dashboard` - Dashboard view
- `/users` - User management
- `/companies` - Company management
- `/applications` - Application tracking

## Development Commands

```bash
# Start dev server
npm start

# Build for production
npm run build

# Run tests
npm test

# Watch mode (auto-rebuild)
npm run watch
```

## Project Structure

```
frontend/
├── src/
│   ├── app/
│   │   ├── features/
│   │   │   ├── dashboard/
│   │   │   ├── users/
│   │   │   ├── companies/
│   │   │   └── applications/
│   │   ├── app.component.ts
│   │   ├── app.component.html
│   │   ├── app.component.css
│   │   ├── app.config.ts
│   │   └── app.routes.ts
│   ├── environments/
│   │   ├── environment.ts
│   │   └── environment.prod.ts
│   ├── index.html
│   ├── main.ts
│   └── styles.css
├── angular.json
├── package.json
└── tsconfig.json
```

## Features Implemented

✅ Angular 18 with standalone components
✅ Angular Material UI
✅ Routing configuration
✅ Environment-based configuration
✅ Separated HTML/CSS/TS files
✅ Lazy loading for feature modules
✅ Responsive navigation

## Next Steps

The current implementation includes:
- Basic component structure
- Navigation
- Material UI setup

To complete the frontend, you need to:
1. Implement API services
2. Add forms for creating/editing
3. Connect components to backend API
4. Add error handling
5. Implement filtering and search
6. Add loading indicators

See `tasks.md` for the complete implementation checklist.

## Troubleshooting

### Port 4200 already in use
```bash
# Kill the process using port 4200
lsof -ti:4200 | xargs kill -9

# Or use a different port
ng serve --port 4201
```

### Module not found errors
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

### Angular CLI not found
```bash
# Install Angular CLI globally
npm install -g @angular/cli
```
