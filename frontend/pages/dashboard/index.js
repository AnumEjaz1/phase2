import React, { useState, useEffect } from 'react';
import { useRouter } from 'next/router';
import useAuth from '../../src/hooks/useAuth';
import TodoList from '../../src/components/todos/list';
import TodoForm from '../../src/components/todos/form';
import ChatInterface from '../../src/components/ChatInterface';
import todoService from '../../src/services/todos';

const DashboardPage = () => {
  const router = useRouter();
  const { isAuthenticated, logout, isLoading } = useAuth();
  const [todos, setTodos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [showForm, setShowForm] = useState(false);
  const [editingTodo, setEditingTodo] = useState(null);
  const [currentUser, setCurrentUser] = useState(null);

  // Load user from localStorage (since we have the token)
  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push('/auth/signin');
    }

    // Extract user info from token if available
    const token = localStorage.getItem('access_token');
    if (token) {
      try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        setCurrentUser(payload);
      } catch (e) {
        console.error('Error parsing token:', e);
      }
    }
  }, [isAuthenticated, isLoading, router]);

  // Load todos when user is authenticated
  useEffect(() => {
    if (isAuthenticated && currentUser?.sub) {
      loadTodos();
    }
  }, [isAuthenticated, currentUser]);

  const loadTodos = async () => {
    try {
      setLoading(true);
      const userTodos = await todoService.getUserTodos(currentUser.sub);
      setTodos(userTodos);
      setError(null);
    } catch (err) {
      setError(err.message || 'Failed to load todos');
      console.error('Error loading todos:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateTodo = async (todoData) => {
    try {
      const newTodo = await todoService.createUserTodo(currentUser.sub, todoData);
      setTodos([newTodo, ...todos]);
      setShowForm(false);
    } catch (err) {
      setError(err.message || 'Failed to create todo');
      console.error('Error creating todo:', err);
    }
  };

  const handleUpdateTodo = async (todoData) => {
    try {
      const updatedTodo = await todoService.updateUserTodo(currentUser.sub, editingTodo.id, todoData);
      setTodos(todos.map(todo => todo.id === updatedTodo.id ? updatedTodo : todo));
      setEditingTodo(null);
      setShowForm(false);
    } catch (err) {
      setError(err.message || 'Failed to update todo');
      console.error('Error updating todo:', err);
    }
  };

  const handleToggleTodo = async (todo) => {
    try {
      const updatedTodo = await todoService.updateUserTodo(currentUser.sub, todo.id, {
        completed: !todo.completed
      });
      setTodos(todos.map(t => t.id === todo.id ? updatedTodo : t));
    } catch (err) {
      setError(err.message || 'Failed to update todo');
      console.error('Error toggling todo:', err);
    }
  };

  const handleDeleteTodo = async (todo) => {
    if (window.confirm('Are you sure you want to delete this todo?')) {
      try {
        await todoService.deleteUserTodo(currentUser.sub, todo.id);
        setTodos(todos.filter(t => t.id !== todo.id));
      } catch (err) {
        setError(err.message || 'Failed to delete todo');
        console.error('Error deleting todo:', err);
      }
    }
  };

  const handleEditTodo = (todo) => {
    setEditingTodo(todo);
    setShowForm(true);
  };

  const handleFormSubmit = (todoData) => {
    if (editingTodo) {
      handleUpdateTodo(todoData);
    } else {
      handleCreateTodo(todoData);
    }
  };

  const handleCancelForm = () => {
    setShowForm(false);
    setEditingTodo(null);
  };

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-primary-50 via-secondary-50 to-primary-100 p-4">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-500 mx-auto"></div>
          <p className="mt-4 text-secondary-600">Loading...</p>
        </div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return null; // Redirect will happen in useEffect
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 via-secondary-50 to-primary-100">
      {/* Header */}
      <header className="bg-white/90 backdrop-blur-sm border-b border-secondary-200 sticky top-0 z-10">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <div className="w-10 h-10 bg-gradient-to-br from-primary-500 to-primary-600 rounded-xl flex items-center justify-center">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 002 2h2a2 2 0 002-2" />
                </svg>
              </div>
              <h1 className="text-2xl font-bold text-secondary-900">TaskFlow</h1>
            </div>

            <div className="flex items-center space-x-4">
              <span className="text-secondary-600 text-sm">
                Welcome back, {currentUser?.email || 'User'}!
              </span>
              <button
                onClick={logout}
                className="btn btn-outline-secondary px-4 py-2 text-sm"
              >
                <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
                </svg>
                Sign out
              </button>
            </div>
          </div>
        </div>
      </header>

      <main className="container mx-auto px-4 py-8">
        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="card bg-white/90 backdrop-blur-sm border-0 shadow-xl p-6">
            <div className="flex items-center">
              <div className="w-12 h-12 bg-gradient-to-br from-primary-500 to-primary-600 rounded-xl flex items-center justify-center">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 002 2h2a2 2 0 002-2" />
                </svg>
              </div>
              <div className="ml-4">
                <p className="text-sm text-secondary-600">Total Tasks</p>
                <p className="text-2xl font-bold text-secondary-900">{todos.length}</p>
              </div>
            </div>
          </div>

          <div className="card bg-white/90 backdrop-blur-sm border-0 shadow-xl p-6">
            <div className="flex items-center">
              <div className="w-12 h-12 bg-gradient-to-br from-success-500 to-success-600 rounded-xl flex items-center justify-center">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
              </div>
              <div className="ml-4">
                <p className="text-sm text-secondary-600">Completed</p>
                <p className="text-2xl font-bold text-secondary-900">
                  {todos.filter(todo => todo.completed).length}
                </p>
              </div>
            </div>
          </div>

          <div className="card bg-white/90 backdrop-blur-sm border-0 shadow-xl p-6">
            <div className="flex items-center">
              <div className="w-12 h-12 bg-gradient-to-br from-warning-500 to-warning-600 rounded-xl flex items-center justify-center">
                <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <div className="ml-4">
                <p className="text-sm text-secondary-600">Pending</p>
                <p className="text-2xl font-bold text-secondary-900">
                  {todos.filter(todo => !todo.completed).length}
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Action Bar */}
        <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center mb-8 gap-4">
          <h2 className="text-3xl font-bold text-secondary-900">Your Tasks</h2>

          <button
            onClick={() => {
              setEditingTodo(null);
              setShowForm(true);
            }}
            className="btn btn-primary px-6 py-3 flex items-center"
          >
            <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            Add New Task
          </button>
        </div>

        {/* Error Message */}
        {error && (
          <div className="mb-6 p-4 bg-error-50 border border-error-200 rounded-xl text-error-700">
            <div className="flex items-center">
              <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <span>{error}</span>
            </div>
          </div>
        )}

        {/* Todo Form */}
        {showForm && (
          <div className="mb-8 card bg-white/90 backdrop-blur-sm border-0 shadow-2xl p-6">
            <h3 className="text-xl font-semibold text-secondary-900 mb-6">
              {editingTodo ? 'Edit Task' : 'Create New Task'}
            </h3>
            <TodoForm
              onSubmit={handleFormSubmit}
              initialData={editingTodo}
              onCancel={handleCancelForm}
            />
          </div>
        )}

        {/* Todo List */}
        {loading ? (
          <div className="text-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-500 mx-auto"></div>
            <p className="mt-4 text-secondary-600">Loading your tasks...</p>
          </div>
        ) : (
          <TodoList
            todos={todos}
            onToggle={handleToggleTodo}
            onDelete={handleDeleteTodo}
            onEdit={handleEditTodo}
          />
        )}

        {todos.length === 0 && !loading && !showForm && (
          <div className="text-center py-12">
            <div className="mx-auto w-24 h-24 bg-gradient-to-br from-primary-100 to-primary-200 rounded-full flex items-center justify-center mb-6">
              <svg className="w-12 h-12 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 002 2h2a2 2 0 002-2" />
              </svg>
            </div>
            <h3 className="text-2xl font-semibold text-secondary-900 mb-2">No tasks yet</h3>
            <p className="text-secondary-600 mb-6">Get started by creating your first task!</p>
            <button
              onClick={() => setShowForm(true)}
              className="btn btn-primary px-6 py-3 flex items-center mx-auto"
            >
              <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
              </svg>
              Create Your First Task
            </button>
          </div>
        )}
      </main>

      {/* Chat Interface Section */}
      <div className="container mx-auto px-4 py-8">
        <div className="bg-white/90 backdrop-blur-sm border-0 shadow-xl rounded-xl p-6">
          <h2 className="text-3xl font-bold text-secondary-900 mb-6">AI Assistant Chat</h2>
          <div className="h-[500px]">
            <ChatInterface userId={currentUser?.sub} />
          </div>
        </div>
      </div>
    </div>
  );
};

export default DashboardPage;