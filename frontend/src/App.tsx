import { BrowserRouter, Routes, Route, Link, useParams } from 'react-router-dom';
import { useAuth } from './hooks/useAuth';
import { SignalGenerator, SignalList, SignalDetail } from './components/SignalComponents';
import { useAuth } from './hooks/useAuth';

// import './App.css';

function App() {
  const { user, login, logout, isAdmin, isOperator, isViewer, loading } = useAuth();

  return (
    <BrowserRouter>
      <div className="app">
        <header className="app-header">
          <h1>Signal Lab</h1>
          <nav>
            <Link to="/">Generate</Link>
            <Link to="/signals">Signals</Link>
            {user ? (
              <>
                <span>Welcome, {user.username}</span>
                {isAdmin && <Link to="/admin">Admin</Link>}
                {isOperator && <Link to="/operator">Operator</Link>}
                {isViewer && <Link to="/viewer">Viewer</Link>}
                <button onClick={logout}>Logout</button>
              </>
            ) : (
              <button onClick={login}>Login</button>
            )}
          </nav>
        </header>
        <main className="app-main">
          {loading ? (
            <p>Loading...</p>
          ) : (
            <>
              <Routes>
                <Route path="/" element={<SignalGenerator />} />
                <Route path="/signals" element={<SignalList />} />
                <Route path="/signals/:id" element={<SignalDetailPage />} />
                {isAdmin && <Route path="/admin" element={<div>Admin Panel</div>} />}
                {isOperator && <Route path="/operator" element={<div>Operator Tools</div>} />}
                {isViewer && <Route path="/viewer" element={<div>Viewer Dashboard</div>} />}
              </Routes>
            </>
          )}
        </main>
      </div>
    </BrowserRouter>
  );
}

function SignalDetailPage() {
  const { id } = useParams<{ id: string }>();
  return <SignalDetail signalId={Number(id)} />;
}

export default App;
