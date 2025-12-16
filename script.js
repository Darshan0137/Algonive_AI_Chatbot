// script.js - very simple client code
const chat = document.getElementById("chat");
const text = document.getElementById("text");
const send = document.getElementById("send");

function addMessage(t, cls) {
  const d = document.createElement("div");
  d.innerText = t;
  d.className = "msg " + cls;
  chat.appendChild(d);
  chat.scrollTop = chat.scrollHeight;
}

async function sendMessage() {
  const message = text.value.trim();
  if (!message) return;
  addMessage(message, "user");
  text.value = "";

  try {
    const res = await fetch("http://127.0.0.1:5000/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    const data = await res.json();
    addMessage(data.reply || "No reply", "bot");
  } catch (e) {
    addMessage("Server error. Check backend.", "bot");
    console.error(e);
  }
}

send.addEventListener("click", sendMessage);
text.addEventListener("keydown", (e) => { if (e.key === "Enter") sendMessage(); });
