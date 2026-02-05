import '../src/styles/globals.css';
import React from 'react';
import { ThemeProvider } from '../src/contexts/ThemeContext';

function MyApp({ Component, pageProps }) {
  return (
    <ThemeProvider>
      <Component {...pageProps} />
    </ThemeProvider>
  );
}

export default MyApp;