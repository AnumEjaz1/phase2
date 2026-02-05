import { useState, useEffect } from 'react';
import authService from '../services/auth';

const useAuth = () => {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const checkAuthStatus = async () => {
      try {
        const isValid = await authService.verifyToken();
        setIsAuthenticated(isValid);
      } catch (error) {
        setIsAuthenticated(false);
      } finally {
        setIsLoading(false);
      }
    };

    checkAuthStatus();
  }, []);

  const login = async (credentials) => {
    try {
      const result = await authService.signin(credentials);
      setIsAuthenticated(true);
      return result;
    } catch (error) {
      throw error;
    }
  };

  const register = async (userData) => {
    try {
      const result = await authService.signup(userData);
      return result;
    } catch (error) {
      throw error;
    }
  };

  const logout = async () => {
    try {
      await authService.signout();
      setIsAuthenticated(false);
    } catch (error) {
      console.error('Logout error:', error);
      // Even if the server logout fails, we should clear the local token
      localStorage.removeItem('access_token');
      setIsAuthenticated(false);
    }
  };

  const checkAuth = async () => {
    const isValid = await authService.verifyToken();
    setIsAuthenticated(isValid);
    setIsLoading(false);
    return isValid;
  };

  return {
    isAuthenticated,
    isLoading,
    login,
    register,
    logout,
    checkAuth
  };
};

export default useAuth;