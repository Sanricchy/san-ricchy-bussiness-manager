import { useEffect, useState } from "react";
import "./App.css";
const API = "http://127.0.0.1:8000";
function App() {
  const [customers, setCustomers] = useState([]);
  const [status, setStatus] = useState("Checking backend...");
  useEffect(() => {
    fetch(`${API}/health`).then(() => setStatus("Connected")).catch(() => setStatus("Backend not running"));
    fetch(`${API}/customers`).then(r => r.json()).then(d => setCustomers(d)).catch(() => setCustomers([]));
  }, []);
  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand"><h2>SAN RICCHY</h2><span>BUSINESS MANAGER</span></div>
        <nav>
          <a className="active" href="#">📊 Dashboard</a>
          <a href="#">👥 Customers</a>
          <a href="#">🛒 Sales</a>
          <a href="#">📦 Inventory</a>
          <a href="#">💰 Expenses</a>
          <a href="#">⚙️ Settings</a>
        </nav>
      </aside>
      <main className="main">
        <header><div><h1>Business Dashboard</h1><p>Welcome to SAN RICCHY Business Manager</p></div>
        <div className="status">Backend: <strong>{status}</strong></div></header>
        <section className="stats">
          <article><span>Total Customers</span><h2>{customers.length}</h2></article>
          <article><span>Total Sales</span><h2>₦0</h2></article>
          <article><span>Inventory Items</span><h2>0</h2></article>
          <article><span>Expenses</span><h2>₦0</h2></article>
        </section>
        <section className="panel"><h2>Recent Customers</h2>
          {customers.length === 0 ? <p>No customers registered yet.</p> : customers.map(c => <div className="customer" key={c.id}><strong>{c.full_name}</strong><span>{c.email}</span></div>)}
        </section>
        <footer>SAN RICCHY TECHNOLOGIES © 2026</footer>
      </main>
    </div>
  );
}
export default App;