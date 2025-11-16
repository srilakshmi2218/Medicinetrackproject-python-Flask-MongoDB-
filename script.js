const apiUrl = "http://127.0.0.1:5000"; // Flask backend URL

// 🩺 Fetch all medicines
async function fetchMedicines() {
  const response = await fetch(`${apiUrl}/medicines`);
  const data = await response.json();
  const tableBody = document.getElementById("tableBody");
  tableBody.innerHTML = "";

  data.forEach((med) => {
    tableBody.innerHTML += `
      <tr>
        <td>${med.name}</td>
        <td>${med.manufacturer}</td>
        <td>${med.disease}</td>
        <td>${med.age_limit}</td>
        <td>
          <button onclick="deleteMedicine('${med._id}')">Delete</button>
        </td>
      </tr>
    `;
  });
}

// ➕ Add a new medicine
async function addMedicine() {
  const name = document.getElementById("name").value;
  const manufacturer = document.getElementById("manufacturer").value;
  const disease = document.getElementById("disease").value;
  const age_limit = document.getElementById("age_limit").value;

  if (!name || !manufacturer || !disease || !age_limit) {
    alert("Please fill all fields!");
    return;
  }

  const response = await fetch(`${apiUrl}/add_medicine`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, manufacturer, disease, age_limit }),
  });

  if (response.ok) {
    alert("Medicine added successfully!");
    document.getElementById("name").value = "";
    document.getElementById("manufacturer").value = "";
    document.getElementById("disease").value = "";
    document.getElementById("age_limit").value = "";
    fetchMedicines();
  }
}

// ❌ Delete a medicine
async function deleteMedicine(id) {
  const response = await fetch(`${apiUrl}/delete_medicine/${id}`, {
    method: "DELETE",
  });

  if (response.ok) {
    alert("Medicine deleted!");
    fetchMedicines();
  }
}

// 🔁 Load data on page start
fetchMedicines();
