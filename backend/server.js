const express = require('express');
const cors = require('cors');
const app = express();
app.use(cors());
app.use(express.json());

let customers = [
  { id: 1, full_name: "Mama Nkechi", email: "nkechi@test.com", phone: "08030000000", company: "Nkechi Stores" },
  { id: 2, full_name: "Chidi Okoro", email: "chidi@test.com", phone: "08030000001", company: "" }
];

app.get('/health', (req, res) => res.json({ status: "ok" }));
app.get('/customers', (req, res) => res.json(customers));

app.listen(8000, () => console.log("Backend running on http://127.0.0.1:8000"));