const userInput = document.getElementById("userInput");
const sendButton = document.getElementById("sendButton");
const chatWindow = document.getElementById("chatWindow");

const params = new URLSearchParams(window.location.search);

const stream = params.get("stream") || "Unknown";
const strongestInterest = params.get("interest") || "Unknown";
const academicScore = params.get("academic") || "0";
const skillsScore = params.get("skills") || "0";
const personalityScore = params.get("personality") || "0";
const interestsScore = params.get("interests") || "0";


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
        type === "user" ? "You" : "CareerCompassAI";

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

    sendButton.disabled = true;
    sendButton.textContent = "Thinking...";

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                message: message,

                stream: stream,

                strongest_interest: strongestInterest,

                academic_score: academicScore,

                skill_score: skillsScore,

                personality_score: personalityScore,

                interest_score: interestsScore

            })

        });

        const data = await response.json();

        addMessage(data.reply, "ai");

    } catch (error) {

        console.error("CHAT ERROR:", error);

        addMessage(
            "Sorry, I couldn't process that message. Please try again.",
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