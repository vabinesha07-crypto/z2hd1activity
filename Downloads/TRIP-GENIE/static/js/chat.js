const chatForm = document.getElementById("chat-form");
const chatInput = document.getElementById("chat-input");
const chatMessages = document.getElementById("chat-messages");
const sendButton = document.getElementById("chat-send");
const legacyResponse = document.getElementById("chat-response");

function addChatMessage(message, role) {
  const bubble = document.createElement("div");
  bubble.className = `chat-bubble ${role === "user" ? "user-bubble" : "assistant-bubble"}`;
  bubble.textContent = message;
  chatMessages.appendChild(bubble);
  chatMessages.scrollTop = chatMessages.scrollHeight;
  return bubble;
}

async function askTripGenie(message) {
  if (!message || !sendButton) return;
  const waiting = chatMessages ? addChatMessage(message, "user") : null;
  const replyTarget = chatMessages
    ? addChatMessage("TripGenie is thinking...", "assistant")
    : legacyResponse;
  if (!chatMessages && legacyResponse) {
    legacyResponse.style.display = "block";
    legacyResponse.textContent = "TripGenie is thinking...";
  }
  sendButton.disabled = true;
  sendButton.textContent = "Thinking...";
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message})
    });
    const data = await response.json();
    if (chatMessages) replyTarget.textContent = data.reply || "No response received.";
    else if (legacyResponse) legacyResponse.textContent = data.reply || "No response received.";
  } catch (error) {
    if (chatMessages) replyTarget.textContent = "Could not reach the assistant. Please check that the app is running and try again.";
    else if (legacyResponse) legacyResponse.textContent = "Could not reach the assistant. Please try again.";
  } finally {
    sendButton.disabled = false;
    sendButton.textContent = chatForm ? "Send" : "Ask";
    if (chatMessages) chatMessages.scrollTop = chatMessages.scrollHeight;
  }
}

if (chatInput && sendButton) {
  if (chatForm) {
    chatForm.addEventListener("submit", (event) => {
      event.preventDefault();
      const message = chatInput.value.trim();
      if (!message) return;
      chatInput.value = "";
      askTripGenie(message);
    });
  } else {
    sendButton.addEventListener("click", () => {
      const message = chatInput.value.trim();
      if (!message) return;
      chatInput.value = "";
      askTripGenie(message);
    });
    chatInput.addEventListener("keydown", (event) => {
      if (event.key === "Enter") sendButton.click();
    });
  }
  document.querySelectorAll("[data-prompt]").forEach((button) => {
    button.addEventListener("click", () => askTripGenie(button.dataset.prompt));
  });
}
