import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource/tilt-neon/400.css';
import '@fontsource/bungee/400.css';
import '@fontsource-variable/hanken-grotesk/index.css';
import './styles.css';
import App from './App.jsx';

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
