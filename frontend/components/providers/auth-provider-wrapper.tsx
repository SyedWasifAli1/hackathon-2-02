'use client';

import { AuthProvider } from '@/lib/hooks/auth-provider';
import { ReactNode } from 'react';

export default function AuthProviderWrapper({ children }: { children: ReactNode }) {
  return <AuthProvider>{children}</AuthProvider>;
}