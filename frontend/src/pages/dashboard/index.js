import React, { useState, useEffect } from 'react';
import { useRouter } from 'next/router';
import useAuth from '../../hooks/useAuth';
import TodoForm from '../../components/todos/form';
import TodoList from '../../components/todos/list';
import todoService from '../../services/todos';
import Head from 'next/head';

const DashboardPage = () => {
  const router = useRouter();
  const { isAuthenticated, isLoading, logout } = useAuth();
  const [todos, setTodos] = useState([]);
  const [editingTodo, setEditingTodo] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [filter, setFilter] = useState('all'); // 'all', 'completed', 'pending'
  const [searchTerm, setSearchTerm] = useState(''); // Search term for filtering

  // Get user ID from token
  const getUserId = () => {
    if (typeof window !== 'undefined') {
      const token = localStorage.getItem('access_token');
      if (token) {
        try {
          const payload = JSON.parse(atob(token.split('.')[1]));
          return payload.sub;
        } catch (e) {
          console.error('Error decoding token:', e);
          return null;
        }
      }
    }
    return null;
  };

  const userId = getUserId();

  // Fetch todos on component mount
  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push('/auth/signin');
      return;
    }

    if (userId) {
      fetchTodos();
    }
  }, [isAuthenticated, isLoading, userId]);

  const fetchTodos = async () => {
    if (!userId) return;

    try {
      setLoading(true);
      const userTodos = await todoService.getUserTodos(userId);
      setTodos(userTodos);
      setError('');
    } catch (err) {
      setError(err.message || 'Failed to load tasks');
      console.error('Error fetching tasks:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleAddTodo = async (todoData) => {
    try {
      const newTodo = await todoService.createUserTodo(userId, todoData);
      setTodos([...todos, newTodo]);
      // Reset form by clearing editingTodo
      setEditingTodo(null);
    } catch (err) {
      setError(err.message || 'Failed to add task');
      console.error('Error adding task:', err);
    }
  };

  const handleUpdateTodo = async (todoData) => {
    try {
      const updatedTodo = await todoService.updateUserTodo(userId, editingTodo.id, todoData);
      setTodos(todos.map(todo => (todo.id === updatedTodo.id ? updatedTodo : todo)));
      setEditingTodo(null);
    } catch (err) {
      setError(err.message || 'Failed to update task');
      console.error('Error updating task:', err);
    }
  };

  const handleToggleTodo = async (todo) => {
    try {
      const updatedTodo = await todoService.updateUserTodo(userId, todo.id, {
        completed: !todo.completed
      });
      setTodos(todos.map(t => (t.id === updatedTodo.id ? updatedTodo : t)));
    } catch (err) {
      setError(err.message || 'Failed to update task');
      console.error('Error updating task:', err);
    }
  };

  const handleDeleteTodo = async (todo) => {
    if (window.confirm(`Are you sure you want to delete "${todo.title}"?`)) {
      try {
        await todoService.deleteUserTodo(userId, todo.id);
        setTodos(todos.filter(t => t.id !== todo.id));
      } catch (err) {
        setError(err.message || 'Failed to delete task');
        console.error('Error deleting task:', err);
      }
    }
  };

  const handleEditTodo = (todo) => {
    setEditingTodo(todo);
  };

  const handleCancelEdit = () => {
    setEditingTodo(null);
  };

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-primary-50 to-secondary-50">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-500 mx-auto mb-4"></div>
          <p className="text-secondary-600">Loading your dashboard...</p>
        </div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return null; // Redirect happens in useEffect
  }

  return (
    <>
      <Head>
        <title>Your Tasks | TaskFlow</title>
        <meta name="description" content="Manage your tasks efficiently with TaskFlow" />
      </Head>

      <div className="min-h-screen bg-gradient-to-br from-primary-50 via-secondary-50 to-primary-100">
        <nav className="bg-white/80 backdrop-blur-sm border-b border-secondary-100 sticky top-0 z-10">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16 items-center">
              <div className="flex items-center">
                <div className="flex-shrink-0 flex items-center">
                  <div className="w-10 h-10 bg-gradient-to-br from-primary-500 to-primary-600 rounded-xl flex items-center justify-center mr-3">
                    <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 002 2h2a2 2 0 002-2" />
                    </svg>
                  </div>
                  <div>
                    <h1 className="text-xl font-bold text-secondary-900">TaskFlow</h1>
                    <p className="text-xs text-secondary-500">Productivity Suite</p>
                  </div>
                </div>
              </div>

              <div className="flex items-center space-x-4">
                {/* Stats Summary */}
                <div className="hidden md:flex items-center space-x-6 bg-white/50 rounded-lg px-4 py-2">
                  <div className="text-center">
                    <div className="text-lg font-bold text-primary-600">{todos.length}</div>
                    <div className="text-xs text-secondary-500">Total</div>
                  </div>
                  <div className="text-center">
                    <div className="text-lg font-bold text-success-600">
                      {todos.filter(t => t.completed).length}
                    </div>
                    <div className="text-xs text-secondary-500">Done</div>
                  </div>
                  <div className="text-center">
                    <div className="text-lg font-bold text-warning-600">
                      {todos.filter(t => !t.completed).length}
                    </div>
                    <div className="text-xs text-secondary-500">Pending</div>
                  </div>
                </div>

                <div className="flex items-center space-x-4">
                  <span className="text-sm text-secondary-600 hidden sm:block">
                    {typeof window !== 'undefined' && localStorage.getItem('user_email')}
                  </span>
                  <button
                    onClick={logout}
                    className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-error-600 hover:bg-error-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-error-500 transition-all duration-200 hover:scale-105"
                  >
                    <svg className="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1" />
                    </svg>
                    Sign out
                  </button>
                </div>
              </div>
            </div>
          </div>
        </nav>

        <main className="max-w-6xl mx-auto py-8 px-4 sm:px-6 lg:px-8">
          <div className="mb-8">
            <div className="text-center mb-8">
              <h2 className="text-4xl font-bold text-secondary-900 mb-3">Your Tasks</h2>
              <p className="text-lg text-secondary-600 max-w-2xl mx-auto">
                Stay organized and boost your productivity with smart task management
              </p>
            </div>

            {/* Quick Actions */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
              <div className="bg-gradient-to-r from-blue-50 to-blue-100 rounded-xl p-6 border border-blue-200">
                <div className="flex items-center">
                  <div className="flex-shrink-0 w-12 h-12 bg-blue-500 rounded-lg flex items-center justify-center mr-4">
                    <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                    </svg>
                  </div>
                  <div>
                    <h3 className="text-lg font-semibold text-blue-900">Quick Add</h3>
                    <p className="text-blue-700 text-sm">Create a new task instantly</p>
                  </div>
                </div>
              </div>

              <div className="bg-gradient-to-r from-green-50 to-green-100 rounded-xl p-6 border border-green-200">
                <div className="flex items-center">
                  <div className="flex-shrink-0 w-12 h-12 bg-green-500 rounded-lg flex items-center justify-center mr-4">
                    <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                  </div>
                  <div>
                    <h3 className="text-lg font-semibold text-green-900">Track Progress</h3>
                    <p className="text-green-700 text-sm">Monitor your completion rate</p>
                  </div>
                </div>
              </div>

              <div className="bg-gradient-to-r from-purple-50 to-purple-100 rounded-xl p-6 border border-purple-200">
                <div className="flex items-center">
                  <div className="flex-shrink-0 w-12 h-12 bg-purple-500 rounded-lg flex items-center justify-center mr-4">
                    <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                    </svg>
                  </div>
                  <div>
                    <h3 className="text-lg font-semibold text-purple-900">Smart Sort</h3>
                    <p className="text-purple-700 text-sm">Organize by priority & date</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {error && (
            <div className="mb-6 p-4 bg-error-50 border-l-4 border-error-500 rounded-lg animate-fade-in shadow-lg">
              <div className="flex items-center">
                <div className="flex-shrink-0">
                  <svg className="w-5 h-5 text-error-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                </div>
                <div className="ml-3">
                  <p className="text-sm text-error-700">{error}</p>
                </div>
              </div>
            </div>
          )}

          {/* Todo Form */}
          <div className="mb-8 animate-fade-in">
            <div className="bg-white/90 backdrop-blur-sm rounded-2xl p-6 shadow-xl border border-secondary-100">
              <h3 className="text-xl font-semibold text-secondary-900 mb-4 flex items-center">
                <svg className="w-5 h-5 mr-2 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                </svg>
                {editingTodo ? 'Edit Task' : 'Add New Task'}
              </h3>
              <TodoForm
                onSubmit={editingTodo ? handleUpdateTodo : handleAddTodo}
                initialData={editingTodo}
                onCancel={editingTodo ? handleCancelEdit : null}
              />
            </div>
          </div>

          {/* Todo List */}
          <div className="animate-fade-in">
            <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-6">
              <div className="flex items-center">
                <svg className="w-5 h-5 mr-2 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 002 2h2a2 2 0 002-2" />
                </svg>
                <h3 className="text-xl font-semibold text-secondary-900">
                  Your Tasks ({todos.length})
                </h3>
              </div>

              <div className="flex flex-col sm:flex-row gap-3 w-full sm:w-auto">
                {/* Search Bar */}
                <div className="relative">
                  <input
                    type="text"
                    placeholder="Search tasks..."
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    className="w-full sm:w-64 px-4 py-2 pl-10 text-base border-2 border-secondary-200 rounded-xl focus:border-primary-500 focus:ring-4 focus:ring-primary-100 transition-all duration-200"
                  />
                  <svg className="w-5 h-5 text-secondary-400 absolute left-3 top-2.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                  </svg>
                </div>

                {/* Filter Controls */}
                <div className="flex space-x-2">
                  <button
                    onClick={() => setFilter('all')}
                    className={`px-3 py-1.5 text-sm rounded-lg transition-colors duration-200 ${
                      filter === 'all'
                        ? 'bg-primary-100 text-primary-700 border border-primary-300'
                        : 'bg-white/80 hover:bg-white border border-secondary-200'
                    }`}
                  >
                    All
                  </button>
                  <button
                    onClick={() => setFilter('completed')}
                    className={`px-3 py-1.5 text-sm rounded-lg transition-colors duration-200 ${
                      filter === 'completed'
                        ? 'bg-success-100 text-success-700 border border-success-300'
                        : 'bg-success-50 hover:bg-success-100 border border-success-200'
                    }`}
                  >
                    Done
                  </button>
                  <button
                    onClick={() => setFilter('pending')}
                    className={`px-3 py-1.5 text-sm rounded-lg transition-colors duration-200 ${
                      filter === 'pending'
                        ? 'bg-warning-100 text-warning-700 border border-warning-300'
                        : 'bg-warning-50 hover:bg-warning-100 border border-warning-200'
                    }`}
                  >
                    Pending
                  </button>
                </div>
              </div>
            </div>

            {loading ? (
              <div className="text-center py-16 bg-white/50 rounded-2xl">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-500 mx-auto mb-4"></div>
                <p className="text-secondary-600">Loading your tasks...</p>
              </div>
            ) : (
              <>
                {(() => {
                  // First filter by the selected filter
                  let filteredTodos = todos;
                  if (filter === 'completed') {
                    filteredTodos = todos.filter(todo => todo.completed);
                  } else if (filter === 'pending') {
                    filteredTodos = todos.filter(todo => !todo.completed);
                  }

                  // Then filter by search term
                  if (searchTerm) {
                    filteredTodos = filteredTodos.filter(todo =>
                      todo.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
                      (todo.description && todo.description.toLowerCase().includes(searchTerm.toLowerCase()))
                    );
                  }

                  return filteredTodos.length === 0 ? (
                    <div className="text-center py-16 bg-white/50 rounded-2xl">
                      <div className="mx-auto w-20 h-20 bg-gradient-to-br from-primary-100 to-primary-200 rounded-full flex items-center justify-center mb-6">
                        <svg className="w-10 h-10 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 002 2h2a2 2 0 002-2" />
                        </svg>
                      </div>
                      <h3 className="text-xl font-medium text-secondary-900 mb-2">
                        {searchTerm
                          ? 'No matching tasks'
                          : filter === 'all' ? 'No tasks yet' :
                           filter === 'completed' ? 'No completed tasks' : 'No pending tasks'}
                      </h3>
                      <p className="text-secondary-600 mb-6">
                        {searchTerm
                          ? `No tasks match "${searchTerm}". Try a different search.`
                          : filter === 'all' ? 'Add your first task to get started on your productivity journey!' :
                           filter === 'completed' ? 'Complete some tasks to see them here.' :
                           'You have completed all your tasks! Great job!'}
                      </p>
                      {!searchTerm && filter !== 'completed' && (
                        <button
                          onClick={() => setEditingTodo(null)}
                          className="inline-flex items-center px-6 py-3 bg-gradient-to-r from-primary-500 to-primary-600 text-white font-medium rounded-lg hover:from-primary-600 hover:to-primary-700 transition-all duration-200 shadow-lg hover:shadow-xl"
                        >
                          <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                          </svg>
                          Create New Task
                        </button>
                      )}
                    </div>
                  ) : (
                    <div className="bg-white/50 rounded-2xl p-6 shadow-lg border border-secondary-100">
                      <TodoList
                        todos={filteredTodos}
                        onToggle={handleToggleTodo}
                        onDelete={handleDeleteTodo}
                        onEdit={handleEditTodo}
                      />
                    </div>
                  );
                })()}
              </>
            )}
          </div>
        </main>
      </div>
    </>
  );
};

export default DashboardPage;