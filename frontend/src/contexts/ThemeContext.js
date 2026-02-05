import React, { createContext, useContext, useState, useEffect } from 'react';

const ThemeContext = createContext();

const themes = {
  ocean: {
    name: 'Ocean',
    primary: '#3b82f6',
    secondary: '#64748b',
    success: '#10b981',
    warning: '#f59e0b',
    error: '#ef4444',
    background: 'linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%)',
  },
  forest: {
    name: 'Forest',
    primary: '#10b981',
    secondary: '#64748b',
    success: '#10b981',
    warning: '#f59e0b',
    error: '#ef4444',
    background: 'linear-gradient(135deg, #f0fdf4 0%, #dcfce7 100%)',
  },
  sunset: {
    name: 'Sunset',
    primary: '#f97316',
    secondary: '#64748b',
    success: '#10b981',
    warning: '#f59e0b',
    error: '#ef4444',
    background: 'linear-gradient(135deg, #fff7ed 0%, #ffedd5 100%)',
  },
  twilight: {
    name: 'Twilight',
    primary: '#8b5cf6',
    secondary: '#64748b',
    success: '#10b981',
    warning: '#f59e0b',
    error: '#ef4444',
    background: 'linear-gradient(135deg, #f3e8ff 0%, #e9d5ff 100%)',
  },
};

export const ThemeProvider = ({ children }) => {
  const [theme, setTheme] = useState('ocean');

  useEffect(() => {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme && themes[savedTheme]) {
      setTheme(savedTheme);
    }
  }, []);

  const applyTheme = (themeName) => {
    const selectedTheme = themes[themeName];
    if (selectedTheme) {
      document.documentElement.style.setProperty('--primary-theme', selectedTheme.primary);
      document.documentElement.style.setProperty('--secondary-theme', selectedTheme.secondary);
      document.documentElement.style.setProperty('--success-theme', selectedTheme.success);
      document.documentElement.style.setProperty('--warning-theme', selectedTheme.warning);
      document.documentElement.style.setProperty('--error-theme', selectedTheme.error);

      document.body.style.background = selectedTheme.background;

      localStorage.setItem('theme', themeName);
      setTheme(themeName);
    }
  };

  const value = {
    theme,
    themes,
    applyTheme,
    currentTheme: themes[theme],
  };

  return (
    <ThemeContext.Provider value={value}>
      {children}
    </ThemeContext.Provider>
  );
};

export const useTheme = () => {
  const context = useContext(ThemeContext);
  if (!context) {
    throw new Error('useTheme must be used within a ThemeProvider');
  }
  return context;
};