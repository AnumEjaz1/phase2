import React from 'react';

const TodoList = ({ todos, onToggle, onDelete, onEdit }) => {
  if (!todos || todos.length === 0) {
    return (
      <div className="text-center py-12 animate-fade-in">
        <div className="mx-auto w-16 h-16 bg-gradient-to-br from-primary-100 to-primary-200 rounded-full flex items-center justify-center mb-4">
          <svg className="w-8 h-8 text-primary-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
        </div>
        <h3 className="text-lg font-medium text-secondary-900 mb-2">No tasks yet</h3>
        <p className="text-secondary-600">Add your first task to get started!</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {todos.map((todo, index) => (
        <div
          key={todo.id}
          className={`card bg-white/90 backdrop-blur-sm border-0 shadow-lg hover:shadow-2xl transition-all duration-300 animate-fade-in transform hover:-translate-y-0.5 ${
            todo.completed
              ? 'border-l-4 border-l-success-400 bg-gradient-to-r from-success-50/30 to-transparent'
              : 'border-l-4 border-l-primary-400'
          }`}
          style={{ animationDelay: `${index * 50}ms` }}
        >
          <div className="flex items-start justify-between gap-4 p-5">
            <div className="flex items-start space-x-4 flex-1">
              <button
                onClick={() => onToggle(todo)}
                className={`flex-shrink-0 w-7 h-7 rounded-full border-2 flex items-center justify-center transition-all duration-200 ${
                  todo.completed
                    ? 'bg-gradient-to-br from-success-500 to-success-600 border-success-500 shadow-lg shadow-success-200 scale-110'
                    : 'border-secondary-300 hover:border-primary-400 hover:scale-110 hover:bg-primary-50'
                }`}
                aria-label={todo.completed ? "Mark as incomplete" : "Mark as complete"}
              >
                {todo.completed && (
                  <svg className="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
                  </svg>
                )}
              </button>

              <div className="flex-1 min-w-0">
                <h3 className={`text-lg font-semibold transition-all duration-200 ${
                  todo.completed
                    ? 'text-secondary-500 line-through decoration-secondary-300'
                    : 'text-secondary-900'
                }`}>
                  {todo.title}
                </h3>
                {todo.description && (
                  <p className={`mt-2 text-secondary-600 ${
                    todo.completed ? 'opacity-70' : ''
                  }`}>
                    {todo.description}
                  </p>
                )}

                <div className="flex flex-wrap items-center gap-3 mt-4 text-sm">
                  <span className={`inline-flex items-center px-3 py-1 rounded-full text-xs font-medium ${
                    todo.completed
                      ? 'bg-success-100 text-success-800'
                      : 'bg-warning-100 text-warning-800'
                  }`}>
                    <svg className="-ml-0.5 mr-1.5 h-2 w-2" fill="currentColor" viewBox="0 0 8 8">
                      <circle cx="4" cy="4" r="3" />
                    </svg>
                    {todo.completed ? 'Completed' : 'Pending'}
                  </span>

                  <span className="text-secondary-500 flex items-center">
                    <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                    </svg>
                    Created: {new Date(todo.created_at).toLocaleDateString()}
                  </span>

                  {todo.updated_at && todo.updated_at !== todo.created_at && (
                    <span className="text-secondary-500 flex items-center">
                      <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                      </svg>
                      Updated: {new Date(todo.updated_at).toLocaleDateString()}
                    </span>
                  )}
                </div>
              </div>
            </div>

            <div className="flex flex-shrink-0 space-x-2">
              <button
                onClick={() => onEdit(todo)}
                className="btn btn-outline-primary text-sm px-3 py-2 min-w-0 hover:bg-primary-50 transition-all duration-200"
                aria-label="Edit task"
              >
                <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                </svg>
              </button>

              <button
                onClick={() => onDelete(todo)}
                className="btn btn-outline-danger text-sm px-3 py-2 min-w-0 hover:bg-error-50 transition-all duration-200"
                aria-label="Delete task"
              >
                <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                </svg>
              </button>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
};

export default TodoList;