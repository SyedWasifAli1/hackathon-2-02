# Quickstart Guide: Todo Web Frontend

## Prerequisites

- Node.js 18+ installed
- npm or yarn package manager
- Access to the backend API (assumed to be running)

## Setup Instructions

### 1. Clone and Navigate
```bash
# Assuming the frontend will be in the frontend/ directory
cd frontend
```

### 2. Install Dependencies
```bash
npm install
# or
yarn install
```

### 3. Environment Configuration
Create a `.env.local` file with the following variables:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
NEXT_PUBLIC_JWT_SECRET=<jwt-secret-for-validation>
```

### 4. Run Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

## Key Features

### Authentication Flow
1. Visit `/login` or `/register` to authenticate
2. Better Auth will handle the authentication process
3. JWT token will be stored and used for API calls
4. Protected routes will automatically redirect unauthenticated users

### Task Management
1. Navigate to `/dashboard` or `/tasks` to view your tasks
2. Create new tasks via `/tasks/create`
3. Edit existing tasks via `/tasks/[id]/edit`
4. Mark tasks as complete/incomplete using the toggle buttons

## Project Structure

```
frontend/
├── app/                    # Next.js App Router pages
│   ├── (auth)/            # Public authentication routes
│   │   ├── login/         # Login page
│   │   │   ├── page.tsx   # Login page component
│   │   │   └── login-form.tsx # Login form component
│   │   └── register/      # Register page
│   │       ├── page.tsx   # Register page component
│   │       └── register-form.tsx # Register form component
│   ├── dashboard/         # User dashboard
│   │   ├── page.tsx       # Dashboard page component
│   │   └── dashboard.tsx  # Dashboard layout component
│   ├── tasks/             # Task management routes
│   │   ├── list/          # Task list page
│   │   │   ├── page.tsx   # Task list page component
│   │   │   └── task-list.tsx # Task list component
│   │   ├── create/        # Task creation page
│   │   │   ├── page.tsx   # Task creation page component
│   │   │   └── task-create-form.tsx # Task creation form component
│   │   └── edit/          # Task editing page
│   │       ├── page.tsx   # Task editing page component
│   │       └── task-edit-form.tsx # Task editing form component
│   ├── layout.tsx         # Root layout
│   ├── page.tsx           # Home page
│   └── providers/         # Context providers
├── components/            # Reusable UI components
│   ├── ui/               # Base UI components
│   │   ├── button.tsx    # Button component
│   │   ├── input.tsx     # Input component
│   │   ├── card.tsx      # Card component
│   │   └── modal.tsx     # Modal component
│   ├── auth/             # Authentication components
│   │   ├── login-button.tsx # Login button component
│   │   └── logout-button.tsx # Logout button component
│   ├── tasks/            # Task-specific components
│   │   ├── task-card.tsx # Task card component
│   │   ├── task-item.tsx # Task item component
│   │   └── task-status-toggle.tsx # Task status toggle component
│   └── forms/            # Form components
│       ├── form-field.tsx # Form field wrapper
│       └── form-error.tsx # Form error display
├── lib/                  # Utilities and services
│   ├── auth/             # Authentication utilities
│   │   └── auth-service.ts # Better Auth service
│   ├── api/              # API client and services
│   │   ├── api-client.ts # API client with JWT handling
│   │   └── task-service.ts # Task-specific API functions
│   ├── types/            # TypeScript type definitions
│   │   ├── user.types.ts # User type definitions
│   │   ├── task.types.ts # Task type definitions
│   │   └── api.types.ts  # API type definitions
│   └── utils/            # General utilities
│       ├── utils.ts      # General utility functions
│       └── validation.ts # Zod schemas and validation
├── hooks/                # Custom React hooks
│   ├── use-auth.ts       # Authentication hook
│   ├── use-tasks.ts      # Task management hook
│   └── use-api.ts        # Generic API hook
└── styles/               # Global styles
    └── globals.css       # Global styles
```

## Running Tests

```bash
npm run test
# or for watch mode
npm run test:watch
```

## Building for Production

```bash
npm run build
npm start
```

## API Integration

The frontend communicates with the backend API using the following patterns:
- All authenticated requests include `Authorization: Bearer {JWT_TOKEN}` header
- Endpoints follow the pattern: `/api/{user_id}/{resource}`
- Error responses follow standard HTTP status codes (401, 403, 404, 500)