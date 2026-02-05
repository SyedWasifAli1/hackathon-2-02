# Research: Todo Web Frontend

## Better Auth Integration Patterns

### Decision: Use Better Auth with Next.js App Router
- **Rationale**: Better Auth provides secure JWT-based authentication that integrates well with Next.js App Router and can be configured to work with our backend's JWT verification system
- **Alternatives considered**: NextAuth.js, Clerk, Supabase Auth - Better Auth was chosen as it aligns with the specification requirements

### Decision: JWT Token Handling Strategy
- **Rationale**: Store JWT tokens in browser storage and include in Authorization header for backend API calls, following the backend's expectation of "Bearer {token}" format
- **Alternatives considered**: Cookie-based storage vs localStorage - localStorage chosen for easier API header manipulation

## Next.js 16+ App Router Architecture

### Decision: Folder Structure for Protected vs Public Routes
- **Rationale**: Use route groups (e.g., (auth)) to separate public authentication pages from protected application routes
- **Alternatives considered**: Middleware-only protection vs component-level protection - combination approach chosen for flexibility

### Decision: Server vs Client Components Strategy
- **Rationale**: Use server components for initial rendering and data fetching, client components for interactive elements and authentication state management
- **Alternatives considered**: All client components vs more granular split - balanced approach chosen for performance and functionality

## API Client Architecture

### Decision: Centralized API Client with Interceptors
- **Rationale**: Create a unified API client that automatically injects JWT tokens and handles common error scenarios
- **Alternatives considered**: Direct fetch calls vs wrapper library - wrapper approach chosen for consistency and maintainability

### Decision: Error Handling Strategy
- **Rationale**: Implement consistent error handling that maps backend error codes (401, 403) to appropriate frontend actions (redirects, notifications)
- **Alternatives considered**: Per-request error handling vs centralized interceptors - centralized approach chosen for consistency

## State Management Approach

### Decision: React State + SWR for Data Fetching
- **Rationale**: Use React's built-in state management for UI state and SWR for server state management with automatic caching and revalidation
- **Alternatives considered**: Redux/Zustand vs React Context vs SWR - SWR chosen for its built-in caching and revalidation features

## Responsive Design Strategy

### Decision: Mobile-First Tailwind CSS Approach
- **Rationale**: Implement responsive design using Tailwind's utility classes with mobile-first approach to ensure accessibility across devices
- **Alternatives considered**: Custom CSS vs CSS frameworks - Tailwind chosen for rapid development and consistency