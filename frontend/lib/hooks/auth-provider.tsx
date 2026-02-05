'use client';

import { useState, useEffect, useContext, createContext, ReactNode, useCallback } from 'react';
import { authService } from '@/lib/auth-service';

interface AuthContextType {
  user: any | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (token: string) => void;
  logout: () => void;
  checkAuthStatus: () => void;
}

const AuthContext = createContext<AuthContextType>({
  user: null,
  isAuthenticated: false,
  isLoading: true,
  login: () => {},
  logout: () => {},
  checkAuthStatus: () => {},
});

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<any | null>(null);
  const [isAuthenticated, setIsAuthenticated] = useState<boolean>(false);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  const checkAuthStatus = useCallback(() => {
    setIsLoading(true);
    const token = authService.getToken();

    if (token && !authService.isTokenExpired(token)) {
      const decodedUser = authService.decodeToken(token);
      setUser(decodedUser);
      setIsAuthenticated(true);
    } else {
      setUser(null);
      setIsAuthenticated(false);
    }

    setIsLoading(false);
  }, []);

  const login = useCallback((token: string) => {
    authService.setToken(token);
    const decodedUser = authService.decodeToken(token);
    setUser(decodedUser);
    setIsAuthenticated(true);
  }, []);

  const logout = useCallback(() => {
    authService.removeToken();
    setUser(null);
    setIsAuthenticated(false);
  }, []);

  useEffect(() => {
    checkAuthStatus();
  }, [checkAuthStatus]);

  const authValue = {
    user,
    isAuthenticated,
    isLoading,
    login,
    logout,
    checkAuthStatus
  };

  return (
    <AuthContext.Provider value={authValue}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  return context;
}