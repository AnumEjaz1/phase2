import axios from 'axios';
import apiClient from './api';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api';

const authService = {
  /**
   * Register a new user
   * @param {Object} userData - User registration data containing email and password
   * @returns {Promise<Object>} - User registration response
   */
  async signup(userData) {
    try {
      const response = await apiClient.post('/auth/signup', userData);
      return response.data;
    } catch (error) {
      if (error.response) {
        throw new Error(error.response.data.detail || 'Signup failed');
      } else if (error.request) {
        throw new Error('Network error: Unable to connect to server');
      } else {
        throw new Error('An unexpected error occurred during signup');
      }
    }
  },

  /**
   * Authenticate a user and get JWT token
   * @param {Object} credentials - User credentials containing email and password
   * @returns {Promise<Object>} - Authentication response with token
   */
  async signin(credentials) {
    try {
      const response = await apiClient.post('/auth/signin', credentials);

      // Store the token in localStorage
      if (response.data.access_token) {
        localStorage.setItem('access_token', response.data.access_token);
      }

      return response.data;
    } catch (error) {
      if (error.response) {
        throw new Error(error.response.data.detail || 'Signin failed');
      } else if (error.request) {
        throw new Error('Network error: Unable to connect to server');
      } else {
        throw new Error('An unexpected error occurred during signin');
      }
    }
  },

  /**
   * Logout the current user
   * @returns {Promise<void>}
   */
  async signout() {
    try {
      await apiClient.post('/auth/signout');
    } catch (error) {
      console.error('Signout error:', error);
    } finally {
      // Remove the token from localStorage regardless of server response
      localStorage.removeItem('access_token');
    }
  },

  /**
   * Check if user is authenticated
   * @returns {boolean} - True if user is authenticated, false otherwise
   */
  isAuthenticated() {
    const token = localStorage.getItem('access_token');
    return !!token;
  },

  /**
   * Get the current user's token
   * @returns {string|null} - The current user's token or null if not authenticated
   */
  getToken() {
    return localStorage.getItem('access_token');
  },

  /**
   * Verify if the token is still valid by making a test request
   * @returns {Promise<boolean>} - True if token is valid, false otherwise
   */
  async verifyToken() {
    try {
      // We could make a request to a protected endpoint to verify the token
      // For now, we'll just check if the token exists and hasn't expired
      const token = this.getToken();
      if (!token) {
        return false;
      }

      // Decode the token to check expiration (basic check)
      try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        const currentTime = Date.now() / 1000;

        if (payload.exp < currentTime) {
          // Token has expired
          this.signout(); // Remove expired token
          return false;
        }

        return true;
      } catch (e) {
        // If we can't decode the token, assume it's invalid
        return false;
      }
    } catch (error) {
      console.error('Token verification error:', error);
      return false;
    }
  }
};

export default authService;