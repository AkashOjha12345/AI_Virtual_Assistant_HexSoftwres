async function sendMessage() {
    const input = document.getElementById("message");
    const chatBox = document.getElementById("chat-box");

    const message = input.value.trim();

    if (message === "") {
        return;
    }

    chatBox.innerHTML += `
        <div>
            <strong>You:</strong> ${message}
        </div>
    `;

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        chatBox.innerHTML += `
            <div>
                <strong>Assistant:</strong> ${data.response}
            </div>
        `;
    } catch (error) {
        chatBox.innerHTML += `
            <div>
                <strong>Assistant:</strong> Server Error
            </div>
        `;
    }

    input.value = "";
    chatBox.scrollTop = chatBox.scrollHeight;
}

document.getElementById("message").addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});