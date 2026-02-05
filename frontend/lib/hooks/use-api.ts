'use client';

import { useState, useCallback, useRef } from 'react';
import { apiClient } from '@/services/api-client';
import { revalidateTag } from 'next/cache';

interface UseApiResult<T> {
  data: T | null;
  loading: boolean;
  error: string | null;
  execute: (revalidateTags?: string[]) => Promise<T>;
  reset: () => void;
}

export function useApi<T>(
  apiCall: () => Promise<T>,
  deps: React.DependencyList = []
): UseApiResult<T> {
  const [data, setData] = useState<T | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const controllerRef = useRef<AbortController | null>(null);

  const execute = useCallback(async (revalidateTags?: string[]) => {
    // Cancel any ongoing request
    if (controllerRef.current) {
      controllerRef.current.abort();
    }

    const controller = new AbortController();
    controllerRef.current = controller;

    setLoading(true);
    setError(null);

    try {
      const result = await apiCall();

      // Revalidate cache tags if provided
      if (revalidateTags && Array.isArray(revalidateTags)) {
        for (const tag of revalidateTags) {
          try {
            revalidateTag(tag);
          } catch (err) {
            console.warn(`Failed to revalidate tag ${tag}:`, err);
          }
        }
      }

      setData(result);
      return result;
    } catch (err) {
      if (err instanceof Error && err.name === 'AbortError') {
        // Request was cancelled, don't update state
        return Promise.reject(err);
      }

      const errorMessage = err instanceof Error
        ? err.message
        : 'An unexpected error occurred';

      setError(errorMessage);
      console.error('API error:', err);
      throw err;
    } finally {
      if (!controller.signal.aborted) {
        setLoading(false);
      }
      controllerRef.current = null;
    }
  }, [apiCall]);

  const reset = useCallback(() => {
    setData(null);
    setError(null);
    // Don't reset loading state here as it could interfere with ongoing requests
  }, []);

  return { data, loading, error, execute, reset };
}