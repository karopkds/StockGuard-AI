import { BrowserRouter, NavLink, Routes, Route } from 'react-router-dom';
import Dashboard from './pages/Dashboard';
import Prediction from './pages/Prediction';
import Assistant from './pages/Assistant';
import './style.css';

export default function App() {
  return (
    <BrowserRouter>
      <header>
        <strong>StockGuard AI</strong>
        <nav>
          <NavLink to="/" end>Dashboard</NavLink>
          <NavLink to="/predict">Prediction</NavLink>
          <NavLink to="/assistant">AI Assistant</NavLink>
        </nav>
      </header>
      <main>
        {import.meta.env.VITE_USE_MOCK === 'true' &&
          <p className="notice">DEMO MODE - simulated UI data</p>}
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/predict" element={<Prediction />} />
          <Route path="/assistant" element={<Assistant />} />
        </Routes>
      </main>
    </BrowserRouter>
  );
}
