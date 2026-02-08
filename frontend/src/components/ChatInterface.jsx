// components/ChatInterface.jsx
import React, { useState, useEffect, useRef } from 'react';
import chatApiService from '../services/chatApi';

const ChatInterface = ({ userId }) => {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [conversationId, setConversationId] = useState(null);
  const messagesEndRef = useRef(null);

  // Load conversation history on component mount
  useEffect(() => {
    if (!userId) {
      // If no userId is provided, initialize with an empty state
      setMessages([]);
      return;
    }

    loadConversationHistory();

    // Load conversation from localStorage if available
    const savedConversation = localStorage.getItem(`conversation_${userId}`);
    if (savedConversation) {
      try {
        const parsed = JSON.parse(savedConversation);
        setMessages(parsed.messages || []);
        setConversationId(parsed.conversationId || null);
      } catch (err) {
        console.error('Error loading conversation from localStorage:', err);
      }
    }
  }, [userId]);

  // Scroll to bottom when messages change
  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const loadConversationHistory = async () => {
    if (!userId) {
      // If no userId is provided, initialize with an empty state
      setMessages([]);
      return;
    }

    try {
      // Generate a temporary conversation ID if none exists
      const tempConversationId = conversationId || `conv_${Date.now()}`;

      // For now, initialize with an empty history
      // In a real implementation, we would fetch from the API
      const history = []; // await chatApiService.getConversationHistory(userId, tempConversationId);
      setMessages(history);
      setConversationId(tempConversationId);
    } catch (err) {
      console.error('Error loading conversation history:', err);
      setError('Failed to load conversation history');
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!inputValue.trim() || isLoading) return;

    const userMessage = {
      id: `msg_${Date.now()}`,
      sender: 'user',
      content: inputValue,
      timestamp: new Date().toISOString(),
      status: 'sent'
    };

    // Add user message to UI immediately
    const updatedMessages = [...messages, userMessage];
    setMessages(updatedMessages);
    setInputValue('');
    setIsLoading(true);
    setError(null);

    try {
      // Prepare message data for API
      const messageData = {
        conversation_id: conversationId || `conv_${Date.now()}`,
        message: inputValue
      };

      // Create a temporary assistant message for streaming
      const assistantMessageId = `msg_${Date.now()}_assistant`;
      const initialAssistantMessage = {
        id: assistantMessageId,
        sender: 'assistant',
        content: '', // Will be populated as we receive chunks
        timestamp: new Date().toISOString(),
        status: 'pending'
      };

      // Add the initial assistant message to the UI
      setMessages(prev => [...prev, initialAssistantMessage]);

      // Send message to API and handle streaming response
      const response = await chatApiService.sendMessage(userId, messageData);
      
      // Update the assistant message with the full response
      setMessages(prev => 
        prev.map(msg => 
          msg.id === assistantMessageId 
            ? { 
                ...msg, 
                content: response.response || response.message || 'No response received',
                status: 'delivered'
              } 
            : msg
        )
      );
      
      // Update conversation ID if it was generated
      if (!conversationId && response.conversationId) {
        setConversationId(response.conversationId);
      }
    } catch (err) {
      console.error('Error sending message:', err);
      
      // Find the temporary assistant message and update it with error
      setMessages(prev => {
        const lastMessage = prev[prev.length - 1];
        if (lastMessage.sender === 'assistant' && lastMessage.status === 'pending') {
          // Replace the temporary assistant message with an error message
          return [
            ...prev.slice(0, -1), // All messages except the last
            { // New error message
              id: `msg_${Date.now()}_error`,
              sender: 'system',
              content: `Error: ${err.message || 'Failed to send message'}`,
              timestamp: new Date().toISOString(),
              status: 'error'
            }
          ];
        } else {
          // If no temporary assistant message, add error at the end
          return [...prev, {
            id: `msg_${Date.now()}_error`,
            sender: 'system',
            content: `Error: ${err.message || 'Failed to send message'}`,
            timestamp: new Date().toISOString(),
            status: 'error'
          }];
        }
      });
      
      setError(err.message || 'Failed to send message');
    } finally {
      setIsLoading(false);
    }
  };

  const handleInputChange = (e) => {
    setInputValue(e.target.value);
  };

  // Save conversation to localStorage whenever messages change
  useEffect(() => {
    if (messages.length > 0 && userId) {
      const conversationData = {
        conversationId,
        messages,
        timestamp: Date.now()
      };
      localStorage.setItem(`conversation_${userId}`, JSON.stringify(conversationData));
    }
  }, [messages, userId, conversationId]);

  const formatTime = (timestamp) => {
    return new Date(timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className="flex flex-col h-full max-w-4xl mx-auto bg-white rounded-lg shadow-md overflow-hidden">
      {/* Chat Header */}
      <div className="bg-gray-100 px-4 py-3 border-b">
        <h2 className="text-lg font-semibold text-gray-800">AI Chat Assistant</h2>
        {conversationId && (
          <p className="text-xs text-gray-500">Conversation: {conversationId.substring(0, 8)}...</p>
        )}
      </div>

      {/* Messages Container */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4 bg-gray-50" style={{ maxHeight: '60vh' }}>
        {messages.length === 0 ? (
          <div className="flex items-center justify-center h-full text-gray-500">
            <p>Start a conversation with the AI assistant...</p>
          </div>
        ) : (
          messages.map((message) => (
            <div
              key={message.id}
              className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`max-w-[80%] rounded-lg px-4 py-2 ${
                  message.sender === 'user'
                    ? 'bg-blue-500 text-white rounded-br-none'
                    : message.sender === 'system'
                    ? 'bg-red-100 text-red-800 border border-red-200'
                    : 'bg-gray-200 text-gray-800 rounded-bl-none'
                }`}
              >
                <div className="whitespace-pre-wrap">{message.content}</div>
                <div
                  className={`text-xs mt-1 ${
                    message.sender === 'user' ? 'text-blue-100' : 'text-gray-500'
                  }`}
                >
                  {formatTime(message.timestamp)}
                </div>
              </div>
            </div>
          ))
        )}
        {isLoading && (
          <div className="flex justify-start">
            <div className="bg-gray-200 text-gray-800 rounded-lg rounded-bl-none px-4 py-2 max-w-[80%]">
              <div className="flex space-x-2">
                <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce"></div>
                <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce delay-100"></div>
                <div className="w-2 h-2 bg-gray-500 rounded-full animate-bounce delay-200"></div>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Error Display */}
      {error && (
        <div className="bg-red-50 border-l-4 border-red-500 p-3 m-3">
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-5 w-5 text-red-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <p className="text-sm text-red-700">{error}</p>
            </div>
          </div>
        </div>
      )}

      {/* Input Area */}
      <form onSubmit={handleSubmit} className="border-t bg-white p-4">
        <div className="flex space-x-2">
          <input
            type="text"
            value={inputValue}
            onChange={handleInputChange}
            disabled={isLoading}
            placeholder="Type your message..."
            className="flex-1 border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            aria-label="Type your message"
          />
          <button
            type="submit"
            disabled={isLoading || !inputValue.trim()}
            className={`px-4 py-2 rounded-lg text-white font-medium ${
              isLoading || !inputValue.trim()
                ? 'bg-gray-400 cursor-not-allowed'
                : 'bg-blue-500 hover:bg-blue-600'
            }`}
          >
            Send
          </button>
        </div>
      </form>
    </div>
  );
};

export default ChatInterface;