
const accessToken = localStorage.getItem("accessToken");

if (!accessToken) {
    window.location.href = "login.html";
}

async function loadDashboard() {

    try {
        // Fetch dashboard statistics
        const statsResponse = await fetch(
            "http://127.0.0.1:8000/api/medicines/dashboard/",
            {
                headers: {
                    "Authorization": `Bearer ${accessToken}`
                }
            }
        );

        if (statsResponse.status === 401) {
            localStorage.removeItem("accessToken");
            localStorage.removeItem("refreshToken");
            window.location.href = "login.html";
            return;
        }

        const stats = await statsResponse.json();

        document.getElementById("totalMedicines").textContent =
            stats.total_medicines;

        document.getElementById("expiredMedicines").textContent =
            stats.expired_medicines;

        document.getElementById("expiringMedicines").textContent =
            stats.expiring_soon;

        document.getElementById("safeMedicines").textContent =
            stats.safe_medicines;


        // Fetch expiry status and medicine details
        const medicineResponse = await fetch(
            "http://127.0.0.1:8000/api/medicines/expiry-status/",
            {
                headers: {
                    "Authorization": `Bearer ${accessToken}`
                }
            }
        );

        const medicineData = await medicineResponse.json();

        displayMedicines(medicineData);

    } catch (error) {

        console.error("Dashboard error:", error);

        document.getElementById("medicineTableBody").innerHTML =
            `<tr><td colspan="6">Unable to load dashboard data.</td></tr>`;
    }
}


// Display medicines in the table
function displayMedicines(data) {

    const tableBody = document.getElementById("medicineTableBody");

    const allMedicines = [
        ...data.expired,
        ...data.expiring_soon,
        ...data.safe
    ];

    if (allMedicines.length === 0) {
        tableBody.innerHTML = `
            <tr>
                <td colspan="6">No medicines found.</td>
            </tr>
        `;
        return;
    }

    tableBody.innerHTML = "";

    allMedicines.forEach(medicine => {

        const row = document.createElement("tr");

        let statusColor;

        if (medicine.status === "Expired") {
            statusColor = "#e74c3c";
        } 
        else if (medicine.status === "Expiring Soon") {
            statusColor = "#f39c12";
        } 
        else {
            statusColor = "#2ecc71";
        }

        row.innerHTML = `
            <td>${escapeHTML(medicine.name)}</td>
            <td>${escapeHTML(medicine.manufacturer || "-")}</td>
            <td>${escapeHTML(medicine.batch_number)}</td>
            <td>${medicine.quantity}</td>
            <td>${medicine.expiry_date}</td>
            <td>
                <span style="
                    background:${statusColor};
                    color:white;
                    padding:5px 10px;
                    border-radius:20px;
                    font-size:12px;
                ">
                    ${medicine.status}
                </span>
            </td>
        `;

        tableBody.appendChild(row);
    });
}


// Basic HTML escaping for text fields
function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    }[character]));
}


// Logout
document.getElementById("logoutBtn").addEventListener("click", function () {

    localStorage.removeItem("accessToken");
    localStorage.removeItem("refreshToken");

    window.location.href = "login.html";
});


// Load dashboard
loadDashboard();
