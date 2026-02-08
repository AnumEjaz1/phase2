// src/services/chatApi.js
import apiClient from './api'; // Use the main API client with auth interceptors

/**
 * API service for chat functionality with JWT authentication
 */
class ChatApiService {
  /**
   * Get conversation history
   * @param {string} userId - The user ID
   * @param {string} conversationId - The conversation ID
   * @returns {Promise<Object>} The conversation history
   */
  async getConversationHistory(userId, conversationId) {
    try {
      const response = await apiClient.get(`/users/${userId}/chat/history`, {
        params: { conversation_id: conversationId }
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  /**
   * Send a message to the chat API
   * @param {string} userId - The user ID
   * @param {Object} messageData - The message data containing conversation_id and message
   * @returns {Promise<Object>} The API response
   */
  async sendMessage(userId, messageData) {
    try {
      const response = await apiClient.post(`/users/${userId}/chat`, messageData);
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  /**
   * Create a new conversation
   * @param {string} userId - The user ID
   * @returns {Promise<Object>} The new conversation object
   */
  async createConversation(userId) {
    try {
      const response = await apiClient.post(`/users/${userId}/chat/conversation`);
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  /**
   * Helper method to handle API errors
   * @param {Object} error - The error object
   * @returns {Object} Formatted error object
   */
  handleError(error) {
    if (error.response) {
      // Server responded with error status
      return {
        status: error.response.status,
        message: error.response.data?.message || 'Server error occurred',
        data: error.response.data
      };
    } else if (error.request) {
      // Request was made but no response received
      return {
        status: 0,
        message: 'Network error: Unable to reach server',
        data: null
      };
    } else {
      // Something else happened
      return {
        status: -1,
        message: error.message || 'An unexpected error occurred',
        data: null
      };
    }
  }
}

// Export singleton instance
const chatApiService = new ChatApiService();
export default chatApiService;

// Export individual methods for easier testing
export const { 
  getConversationHistory, 
  sendMessage, 
  createConversation 
} = chatApiService;