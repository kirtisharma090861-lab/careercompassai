const userInput = document.getElementById("userInput");
const sendButton = document.getElementById("sendButton");
const chatWindow = document.getElementById("chatWindow");
function addMessage(message, type) {
    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message");
    if (type === "user") {
        messageDiv.classList.add("user-message");
    } else {
        messageDiv.classList.add("ai-message");
    }
    const label = document.createElement("div");
    label.classList.add("message-label");
    label.textContent =
        type === "user"
        ? "You"
        : "CareerCompassAI";
    const text = document.createElement("p");
    text.textContent = message;
    messageDiv.appendChild(label);
    messageDiv.appendChild(text);
    chatWindow.appendChild(messageDiv);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}
async function sendMessage() {
    const message = userInput.value.trim();
    if (message === "") {
        return;
    }
    addMessage(message, "user");
    userInput.value = "";
    sendButton.disabled = true
    sendButton.textContent = "Thinking...";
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
        if (data.reply) {
            addMessage(data.reply, "ai");
        } else {
            addMessage(
                "Sorry, I couldn't generate a response.",
                "ai"
            );
        }
    } catch (error) {
        console.error(error);
        addMessage(
            "Something went wrong connecting to the AI.",
            "ai"
        );
    }
    sendButton.disabled = false;
    sendButton.textContent = "Send →";
    userInput.focus();
}
sendButton.addEventListener("click", sendMessage);
userInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});