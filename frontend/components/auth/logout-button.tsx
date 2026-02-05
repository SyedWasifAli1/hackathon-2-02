'use client';

import { useRouter } from 'next/navigation';
import { authService } from '@/lib/auth-service';

interface LogoutButtonProps {
  className?: string;
}

export default function LogoutButton({ className = '' }: LogoutButtonProps) {
  const router = useRouter();

  const handleLogout = () => {
    // Show confirmation dialog
    const confirmed = confirm('Are you sure you want to log out? Your session will end and you\'ll be redirected to the login page.');

    if (!confirmed) {
      return; // User cancelled
    }

    // Clear the authentication token
    authService.removeToken();

    // Redirect to login page
    router.push('/(auth)/login');
    router.refresh(); // Refresh to update UI based on auth state
  };

  return (
    <button
      onClick={handleLogout}
      className={`flex items-center text-gray-600 hover:text-red-600 px-3 py-2 rounded-md text-sm font-medium transition-colors ${className}`}
    >
      <svg
        xmlns="http://www.w3.org/2000/svg"
        className="h-4 w-4 mr-1"
        fill="none"
        viewBox="0 0 24 24"
        stroke="currentColor"
      >
        <path
          strokeLinecap="round"
          strokeLinejoin="round"
          strokeWidth={2}
          d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"
        />
      </svg>
      Logout
    </button>
  );
}