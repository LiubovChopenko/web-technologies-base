document.addEventListener("DOMContentLoaded", function () {
    
    // ==========================================
    // Завдання 3: Кнопка привітання
    // ==========================================
    const button = document.getElementById("hello-btn");
    const greetingDiv = document.getElementById("greeting");
    
    if (button && greetingDiv) {
        button.addEventListener("click", function () {
            greetingDiv.textContent = "Привіт, користувачу!";
        });
    }

    // ==========================================
    // Завдання 4: Валідація Email
    // ==========================================
    const validateBtn = document.getElementById("validate-btn");
    const emailInput = document.getElementById("email-input");
    const emailError = document.getElementById("email-error");
    const emailSuccess = document.getElementById("email-success");

    // Регулярний вираз для перевірки пошти
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (validateBtn) {
        validateBtn.addEventListener("click", function () {
            const emailValue = emailInput.value.trim();
            emailError.style.display = "none";
            emailSuccess.style.display = "none";

            if (emailRegex.test(emailValue)) {
                emailSuccess.style.display = "block";
            } else {
                emailError.style.display = "block";
            }
        });
    }

    // ==========================================
    // Завдання 5: Fetch API (Асинхронний запит)
    // ==========================================
    const sendBtn = document.getElementById("send-btn");
    const messageInput = document.getElementById("user-message");
    const serverResponseDiv = document.getElementById("server-response");

    if (sendBtn) {
        sendBtn.addEventListener("click", async function () {
            const message = messageInput.value.trim();
            
            if (!message) {
                serverResponseDiv.textContent = "Будь ласка, введіть повідомлення.";
                serverResponseDiv.className = "mt-2 text-danger";
                return;
            }

            serverResponseDiv.textContent = "Надсилання...";
            serverResponseDiv.className = "mt-2 text-secondary";

            try {
                const response = await fetch("/api/message", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ message: message })
                });

                if (response.ok) {
                    const data = await response.json();
                    serverResponseDiv.textContent = `Відповідь сервера: ${data.reply}`;
                    serverResponseDiv.className = "mt-2 text-success fw-bold";
                } else {
                    serverResponseDiv.textContent = "Помилка сервера при обробці запиту.";
                    serverResponseDiv.className = "mt-2 text-danger";
                }
            } catch (error) {
                console.error("Помилка fetch:", error);
                serverResponseDiv.textContent = "Помилка з'єднання з сервером.";
                serverResponseDiv.className = "mt-2 text-danger";
            }
        });
    }
});

