import React, { useEffect, useState } from "react";

const API = "http://127.0.0.1:5000";

function App() {
  const [medicines, setMedicines] = useState([]);
  const [form, setForm] = useState({
    name: "",
    manufacturer: "",
    disease: "",
    age_limit: ""
  });

  // Get all medicines
  const loadData = async () => {
    const res = await fetch(`${API}/medicines`);
    const data = await res.json();
    setMedicines(data);
  };

  // Add medicine
  const addMedicine = async () => {
    await fetch(`${API}/add_medicine`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form)
    });
    loadData();
  };

  // Delete medicine
  const deleteMedicine = async (id) => {
    await fetch(`${API}/delete_medicine/${id}`, {
      method: "DELETE"
    });
    loadData();
  };

  useEffect(() => {
    loadData();
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h2>Medicine Management</h2>

      <input placeholder="Name" onChange={e => setForm({...form, name: e.target.value})} /><br/>
      <input placeholder="Manufacturer" onChange={e => setForm({...form, manufacturer: e.target.value})} /><br/>
      <input placeholder="Disease" onChange={e => setForm({...form, disease: e.target.value})} /><br/>
      <input placeholder="Age Limit" onChange={e => setForm({...form, age_limit: e.target.value})} /><br/>

      <button onClick={addMedicine}>Add Medicine</button>

      <h3>All Medicines</h3>
      {medicines.map(med => (
        <div key={med._id}>
          {med.name} — {med.manufacturer}
          <button onClick={() => deleteMedicine(med._id)}>Delete</button>
        </div>
      ))}
    </div>
  );
}

export default App;
