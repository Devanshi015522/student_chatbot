const messagesEl = document.getElementById("messages");
const composer = document.getElementById("composer");
const input = document.getElementById("userInput");
const lastIntentEl = document.getElementById("lastIntent");
const topics = document.getElementById("topics");

function addMessage(text, sender, tag) {
  const row = document.createElement("div");
  row.className = `msg ${sender}`;

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  if (sender === "bot" && tag === "fallback") {
    bubble.classList.add("fallback");
  }
  bubble.textContent = text;

  row.appendChild(bubble);
  messagesEl.appendChild(row);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

async function sendMessage(text) {
  if (!text.trim()) return;

  addMessage(text, "user");
  input.value = "";

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });
    const data = await res.json();

    if (data.error) {
      addMessage("Sorry, something went wrong. Please try again.", "bot", "fallback");
      return;
    }

    addMessage(data.reply, "bot", data.tag);
    lastIntentEl.textContent = `tag: ${data.tag} (${(data.confidence * 100).toFixed(0)}%)`;
  } catch (err) {
    addMessage("I couldn't reach the server. Please check your connection and try again.", "bot", "fallback");
  }
}

composer.addEventListener("submit", (e) => {
  e.preventDefault();
  sendMessage(input.value);
});

topics.addEventListener("click", (e) => {
  const btn = e.target.closest(".topic-chip");
  if (!btn) return;
  sendMessage(btn.dataset.q);
});
