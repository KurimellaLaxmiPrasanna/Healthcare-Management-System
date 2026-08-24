// ====================== USER REGISTRATION ======================

async function registerUser() {

    const data = {
        first_name: document.getElementById("first_name").value,
        last_name: document.getElementById("last_name").value,
        username: document.getElementById("username").value,
        email: document.getElementById("email").value,
        mobile: document.getElementById("mobile").value,
        password: document.getElementById("password").value
    };

    try {

        const response = await fetch("http://127.0.0.1:5000/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        document.getElementById("message").innerHTML = result.message;

    } catch (error) {

        document.getElementById("message").innerHTML = "Server Error!";
        console.log(error);

    }

}


// ====================== USER LOGIN ======================

async function loginUser() {

    const data = {
        username: document.getElementById("username").value,
        password: document.getElementById("password").value
    };

    try {

        const response = await fetch("http://127.0.0.1:5000/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        document.getElementById("message").innerHTML = result.message;

        if (result.message === "Login Successful") {
            window.location.href = "index.html";
        }

    } catch (error) {

        document.getElementById("message").innerHTML = "Server Error!";
        console.log(error);

    }

}


// ====================== PATIENT REGISTRATION ======================

async function registerPatient() {

    const data = {
        patient_name: document.getElementById("patient_name").value,
        age: document.getElementById("age").value,
        gender: document.getElementById("gender").value,
        blood_group: document.getElementById("blood_group").value,
        mobile: document.getElementById("mobile").value,
        address: document.getElementById("address").value,
        disease: document.getElementById("disease").value
    };

    try {

        const response = await fetch("http://127.0.0.1:5000/patient", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        document.getElementById("message").innerHTML = result.message;

    } catch (error) {

        document.getElementById("message").innerHTML = "Server Error!";
        console.log(error);

    }

}
// ====================== PATIENT RECORDS ======================

async function loadPatients() {

    try {

        const response = await fetch("http://127.0.0.1:5000/patients");

        const patients = await response.json();

        let rows = "";

        patients.forEach((patient) => {

            rows += `
            <tr>

                <td>${patient.id}</td>
                <td>${patient.patient_name}</td>
                <td>${patient.age}</td>
                <td>${patient.gender}</td>
                <td>${patient.blood_group}</td>
                <td>${patient.mobile}</td>
                <td>${patient.address}</td>
                <td>${patient.disease}</td>

                <td>

                    <button onclick="editPatient(
                        ${patient.id},
                        '${patient.patient_name}',
                        '${patient.age}',
                        '${patient.gender}',
                        '${patient.blood_group}',
                        '${patient.mobile}',
                        '${patient.address}',
                        '${patient.disease}'
                    )">
                        ✏️ Edit
                    </button>

                    <br><br>

                    <button onclick="deletePatient(${patient.id})">
                        🗑️ Delete
                    </button>

                </td>

            </tr>
            `;

        });

        document.getElementById("patientTable").innerHTML = rows;

    } catch (error) {

        console.log(error);

    }

}


// ====================== BOOK APPOINTMENT ======================

async function bookAppointment() {

    const data = {

        patient_name: document.getElementById("patient_name").value,
        doctor_name: document.getElementById("doctor_name").value,
        appointment_date: document.getElementById("appointment_date").value,
        appointment_time: document.getElementById("appointment_time").value,
        reason: document.getElementById("reason").value

    };

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/appointment",
            {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(data)

            }
        );

        const result = await response.json();

        document.getElementById("message").innerHTML = result.message;

    } catch (error) {

        document.getElementById("message").innerHTML = "Server Error!";

        console.log(error);

    }

}


// ====================== APPOINTMENT RECORDS ======================

async function loadAppointments() {

    try {

        const response = await fetch("http://127.0.0.1:5000/appointments");

        const appointments = await response.json();

        let rows = "";

        appointments.forEach((appointment) => {

            rows += `
            <tr>

                <td>${appointment.id}</td>
                <td>${appointment.patient_name}</td>
                <td>${appointment.doctor_name}</td>
                <td>${appointment.appointment_date}</td>
                <td>${appointment.appointment_time}</td>
                <td>${appointment.reason}</td>

            </tr>
            `;

        });

        document.getElementById("appointmentTable").innerHTML = rows;

    } catch (error) {

        console.log(error);

    }

}
// ====================== SEARCH PATIENT ======================

async function searchPatient() {

    const patientName = document.getElementById("searchPatient").value;

    try {

        const response = await fetch(
            `http://127.0.0.1:5000/search_patient?patient_name=${patientName}`
        );

        const patients = await response.json();

        let rows = "";

        patients.forEach((patient) => {

            rows += `
            <tr>

                <td>${patient.id}</td>
                <td>${patient.patient_name}</td>
                <td>${patient.age}</td>
                <td>${patient.gender}</td>
                <td>${patient.blood_group}</td>
                <td>${patient.mobile}</td>
                <td>${patient.address}</td>
                <td>${patient.disease}</td>

                <td>

                    <button onclick="editPatient(
                        ${patient.id},
                        '${patient.patient_name}',
                        '${patient.age}',
                        '${patient.gender}',
                        '${patient.blood_group}',
                        '${patient.mobile}',
                        '${patient.address}',
                        '${patient.disease}'
                    )">
                        ✏️ Edit
                    </button>

                    <br><br>

                    <button onclick="deletePatient(${patient.id})">
                        🗑️ Delete
                    </button>

                </td>

            </tr>
            `;

        });

        document.getElementById("patientTable").innerHTML = rows;

    } catch (error) {

        console.log(error);

    }

}


// ====================== EDIT PATIENT ======================

async function editPatient(
    id,
    patient_name,
    age,
    gender,
    blood_group,
    mobile,
    address,
    disease
) {

    patient_name = prompt("Patient Name", patient_name);
    age = prompt("Age", age);
    gender = prompt("Gender", gender);
    blood_group = prompt("Blood Group", blood_group);
    mobile = prompt("Mobile", mobile);
    address = prompt("Address", address);
    disease = prompt("Disease", disease);

    const data = {
        id,
        patient_name,
        age,
        gender,
        blood_group,
        mobile,
        address,
        disease
    };

    try {

        const response = await fetch(
            "http://127.0.0.1:5000/update_patient",
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            }
        );

        const result = await response.json();

        alert(result.message);

        loadPatients();

    } catch (error) {

        console.log(error);

    }

}


// ====================== DELETE PATIENT ======================

async function deletePatient(id) {

    const confirmDelete = confirm("Are you sure you want to delete this patient?");

    if (!confirmDelete) {
        return;
    }

    try {

        const response = await fetch(
            `http://127.0.0.1:5000/delete_patient/${id}`,
            {
                method: "DELETE"
            }
        );

        const result = await response.json();

        alert(result.message);

        loadPatients();

    } catch (error) {

        console.log(error);

    }

}
// ====================== DASHBOARD ======================

async function loadDashboard() {

    try {

        const response = await fetch("http://127.0.0.1:5000/dashboard");

        const data = await response.json();

        document.getElementById("totalPatients").innerHTML =
            data.total_patients;

        document.getElementById("totalDoctors").innerHTML =
            data.total_doctors;

        document.getElementById("totalAppointments").innerHTML =
            data.total_appointments;

    } catch (error) {

        console.log(error);

    }

}
// ====================== DOWNLOAD PDF ======================

function downloadPDF() {

    window.open(
        "http://127.0.0.1:5000/download_pdf",
        "_blank"
    );

}