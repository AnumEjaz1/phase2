import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api';

const todoInstance = axios.create({
  baseURL: API_BASE_URL,
});

// Add a request interceptor to include the token in requests
todoInstance.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Add a response interceptor to handle token expiration
todoInstance.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    if (error.response?.status === 401) {
      // Token might be expired, clear it
      localStorage.removeItem('access_token');
    }
    return Promise.reject(error);
  }
);

const todoService = {
  /**
   * Get all todos for a specific user
   * @param {string} userId - The ID of the user whose todos to retrieve
   * @returns {Promise<Array>} - Array of user's todos
   */
  async getUserTodos(userId) {
    try {
      const response = await todoInstance.get(`/users/${userId}/todos`);
      return response.data;
    } catch (error) {
      if (error.response) {
        throw new Error(error.response.data.detail || 'Failed to fetch todos');
      } else if (error.request) {
        throw new Error('Network error: Unable to connect to server');
      } else {
        throw new Error('An unexpected error occurred while fetching todos');
      }
    }
  },

  /**
   * Create a new todo for a specific user
   * @param {string} userId - The ID of the user to create the todo for
   * @param {Object} todoData - Todo data containing title and description
   * @returns {Promise<Object>} - The created todo
   */
  async createUserTodo(userId, todoData) {
    try {
      const response = await todoInstance.post(`/users/${userId}/todos`, todoData);
      return response.data;
    } catch (error) {
      if (error.response) {
        throw new Error(error.response.data.detail || 'Failed to create todo');
      } else if (error.request) {
        throw new Error('Network error: Unable to connect to server');
      } else {
        throw new Error('An unexpected error occurred while creating todo');
      }
    }
  },

  /**
   * Get a specific todo by ID for a specific user
   * @param {string} userId - The ID of the user who owns the todo
   * @param {string} todoId - The ID of the todo to retrieve
   * @returns {Promise<Object>} - The requested todo
   */
  async getUserTodoById(userId, todoId) {
    try {
      const response = await todoInstance.get(`/users/${userId}/todos/${todoId}`);
      return response.data;
    } catch (error) {
      if (error.response) {
        throw new Error(error.response.data.detail || 'Failed to fetch todo');
      } else if (error.request) {
        throw new Error('Network error: Unable to connect to server');
      } else {
        throw new Error('An unexpected error occurred while fetching todo');
      }
    }
  },

  /**
   * Update a specific todo by ID for a specific user
   * @param {string} userId - The ID of the user who owns the todo
   * @param {string} todoId - The ID of the todo to update
   * @param {Object} todoData - Updated todo data
   * @returns {Promise<Object>} - The updated todo
   */
  async updateUserTodo(userId, todoId, todoData) {
    try {
      const response = await todoInstance.put(`/users/${userId}/todos/${todoId}`, todoData);
      return response.data;
    } catch (error) {
      if (error.response) {
        throw new Error(error.response.data.detail || 'Failed to update todo');
      } else if (error.request) {
        throw new Error('Network error: Unable to connect to server');
      } else {
        throw new Error('An unexpected error occurred while updating todo');
      }
    }
  },

  /**
   * Delete a specific todo by ID for a specific user
   * @param {string} userId - The ID of the user who owns the todo
   * @param {string} todoId - The ID of the todo to delete
   * @returns {Promise<void>}
   */
  async deleteUserTodo(userId, todoId) {
    try {
      await todoInstance.delete(`/users/${userId}/todos/${todoId}`);
    } catch (error) {
      if (error.response) {
        throw new Error(error.response.data.detail || 'Failed to delete todo');
      } else if (error.request) {
        throw new Error('Network error: Unable to connect to server');
      } else {
        throw new Error('An unexpected error occurred while deleting todo');
      }
    }
  }
};

export default todoService;