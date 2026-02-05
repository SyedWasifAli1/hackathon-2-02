# Todo Web Frontend

This is the frontend for the Todo Web Application built with Next.js 16+ App Router and Arctic Frost styling.

## Features

- **Authentication**: User registration and login with JWT token management
- **Task Management**: Create, read, update, and delete tasks
- **Responsive Design**: Mobile-first design with Arctic Frost theme
- **Protected Routes**: Authentication-based route protection
- **Modern UI**: Clean, intuitive interface with Arctic Frost color scheme

## Tech Stack

- Next.js 16+ with App Router
- React 19+
- TypeScript
- Tailwind CSS with Arctic Frost theme
- React Hook Form + Zod for form validation
- Lucide React for icons

## Architecture

### Route Groups
- `(auth)` - Authentication-related pages (login, register)
- `(protected)` - User dashboard and task management pages

### Key Components
- `AuthProvider` - Manages authentication state
- `apiClient` - Handles API requests with JWT tokens
- `taskService` - Task-specific API operations
- Custom hooks for authentication and task management

## Environment Variables

- `NEXT_PUBLIC_API_BASE_URL` - Backend API URL (defaults to http://localhost:8000)

## Getting Started

1. Install dependencies: `npm install`
2. Run the development server: `npm run dev`
3. Visit `http://localhost:3000` to see the application

## Folder Structure

```
frontend/
├── app/
│   ├── (auth)/           # Authentication routes
│   │   ├── login/
│   │   └── register/
│   ├── (protected)/      # Protected routes
│   │   ├── dashboard/
│   │   └── tasks/
│   ├── layout.tsx        # Root layout with Arctic Frost styling
│   └── page.tsx          # Home page with redirect logic
├── components/           # Reusable components
├── lib/                  # Utilities and hooks
├── services/             # API services
└── ...
```
