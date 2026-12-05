import { useState, useCallback, useEffect } from 'react';
import type { MeResponse, UserRole } from '../types/api';

export function useAuth() {
  const [user, setUser] = useState<{ user: MeResponse['user'] | null; loading: boolean }>({
    user: null,
    loading: true,
  });

  const login = useCallback(async (): Promise<void> => {
    const resp = await authApi.login();
    // Redirect to Keycloak login page - the browser will be redirected
    // and then come back via the callback
    window.location.href = resp.redirect || '/api/auth/login';
  }, []);

  const logout = useCallback(async (): Promise<void> => {
    await authApi.logout();
    setUser({ user: null, loading: false });
    window.location.href = '/api/auth/logout';
  }, []);

  const fetchUser = useCallback(async (): Promise<void> => {
    setUser.loading = true;
    try {
      const resp = await authApi.me();
      setUser({ user: resp.user, loading: false });
    } catch (error) {
      setUser({ user: null, loading: false });
    }
  }, []);

  useEffect(() => {
    fetchUser();
  }, [fetchUser]);

  const hasRole = useCallback((role: UserRole): boolean => {
    if (!user) return false;
    return user.roles.includes(role);
  }, [user]);

  return {
    user,
    loading,
    login,
    logout,
    fetchUser,
    hasRole,
    isAdmin: hasRole('admin'),
    isOperator: hasRole('operator'),
    isViewer: hasRole('viewer'),
  };
}
