const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const messages = document.getElementById("chat-messages");
const sendButton = document.getElementById("send-button");

function addMessage(text, sender) {
  const row = document.createElement("div");
  row.className = `message ${sender}`;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text; // textContent prevents user text being treated as HTML.
  row.appendChild(bubble);
  messages.appendChild(row);
  messages.scrollTop = messages.scrollHeight;
}

async function sendMessage(text) {
  const question = text.trim();
  if (!question) return;

  addMessage(question, "user");
  input.value = "";
  sendButton.disabled = true;
  sendButton.textContent = "…";

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: question })
    });

    if (!response.ok) throw new Error("Server returned an error.");
    const data = await response.json();
    addMessage(data.reply || "I couldn't create a response. Please try again.", "bot");
  } catch (error) {
    addMessage("I could not connect to the chatbot server. Please check that the app is running and try again.", "bot");
  } finally {
    sendButton.disabled = false;
    sendButton.textContent = "Send";
    input.focus();
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  sendMessage(input.value);
});

document.querySelectorAll(".suggestion").forEach((button) => {
  button.addEventListener("click", () => sendMessage(button.textContent));
});
