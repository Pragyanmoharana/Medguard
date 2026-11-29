
const loginForm = document.getElementById("loginForm");

loginForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const username = document.getElementById("username").value.trim();
    const password = document.getElementById("password").value;
    const message = document.getElementById("loginMessage");

    message.textContent = "";

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/api/medicines/login/",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    username: username,
                    password: password
                })
            }
        );

        const data = await response.json();

        if (response.ok) {

            // Save JWT tokens
            localStorage.setItem("accessToken", data.access);
            localStorage.setItem("refreshToken", data.refresh);

            message.textContent = "Login successful!";

            setTimeout(() => {
               window.location.href = "services.html";
            }, 1000);

        } else {
            message.textContent =
                "Invalid username or password.";
        }

    } catch (error) {
        message.textContent =
            "Unable to connect to MedGuard server.";
    }
});
