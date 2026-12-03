
/* =========================================
   MARAEAI - BROWSER CHAT CONTROLLER
   A DiscoveryProtocol System
   ========================================= */


/* Get interface elements */

const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const chatMessages = document.getElementById("chat-messages");
const sendButton = document.getElementById("send-button");


/* =========================================
   DISPLAY CHAT MESSAGES
   ========================================= */

function addMessage(message, sender) {

    const messageElement = document.createElement("div");

    messageElement.classList.add(
        "message",
        sender === "user"
            ? "user-message"
            : "assistant-message"
    );

    const contentElement = document.createElement("div");

    contentElement.classList.add("message-content");

    // Use textContent to safely display returned text
    contentElement.textContent = message;

    messageElement.appendChild(contentElement);

    chatMessages.appendChild(messageElement);

    // Scroll to the newest message
    chatMessages.scrollTop = chatMessages.scrollHeight;
}


/* =========================================
   SEND QUESTION TO PYTHON SERVER
   ========================================= */

async function sendMessage(message) {

    try {

        const response = await fetch("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });


        const data = await response.json();


        if (!response.ok) {

            throw new Error(
                data.error || "Unable to process your question."
            );

        }


        return data;

    }

    catch (error) {

        console.error("MaraeAI connection error:", error);

        throw error;

    }

}


/* =========================================
   PROCESS CHAT SUBMISSION
   ========================================= */

chatForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const message = userInput.value.trim();

    if (!message) {
        return;
    }


    // Display user's question
    addMessage(message, "user");


    // Clear input
    userInput.value = "";


    // Prevent multiple submissions
    sendButton.disabled = true;
    sendButton.textContent = "Thinking...";


    try {

        // Send question to MaraeAI
        const result = await sendMessage(message);


        // Display engine response
        const reply = formatEngineResponse(result);

        addMessage(reply, "assistant");

    }

    catch (error) {

        addMessage(
            "I couldn't process that request. " + error.message,
            "assistant"
        );

    }

    finally {

        // Restore input controls
        sendButton.disabled = false;
        sendButton.textContent = "Send";

        userInput.focus();

    }

});


/* =========================================
   FORMAT ENGINE RESPONSE
   ========================================= */

function formatEngineResponse(result) {

    if (!result) {
        return "I didn't receive a response from the engine.";
    }


    if (result.error) {
        return result.error;
    }


    if (result.result) {

        const item = result.result;

        let reply = item.name || "Knowledge result";

        if (item.type) {
            reply += "\nType: " + item.type;
        }

        if (item.description) {
            reply += "\n\n" + item.description;
        }

        if (item.region) {
            reply += "\n\nRegion: " + item.region;
        }

        if (item.hierarchy) {

            const hierarchy = Array.isArray(item.hierarchy)
                ? item.hierarchy.join(" → ")
                : item.hierarchy;

            reply += "\n\nHierarchy: " + hierarchy;
        }

        return reply;

    }


    if (result.message) {
        return result.message;
    }


    return JSON.stringify(result, null, 2);

}


/* =========================================
   CHECK SERVER CONNECTION
   ========================================= */

async function checkServer() {

    try {

        const response = await fetch("/api/health");

        const data = await response.json();

        if (data.status === "ok") {
            console.log("MaraeAI server connected.");
        }

    }

    catch (error) {

        console.error(
            "MaraeAI server connection unavailable.",
            error
        );

    }

}


/* =========================================
   INITIALISE CHAT
   ========================================= */

checkServer();

userInput.focus();
