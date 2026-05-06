if (typeof document === "undefined") {
  console.warn("frontend/script.js is meant to run in a browser, not in Node.js.");
} else {
  const chatBox = document.getElementById("chatBox");
  const chatForm = document.getElementById("chatForm");
  const messageInput = document.getElementById("messageInput");
  const apiBaseUrl =
    window.location.protocol === "file:" ? "http://127.0.0.1:8000" : "";

  function appendMessage(role, text) {
    const wrapper = document.createElement("div");
    wrapper.className = `message ${role}`;

    const bubble = document.createElement("span");
    bubble.textContent = text;
    wrapper.appendChild(bubble);

    chatBox.appendChild(wrapper);
    chatBox.scrollTop = chatBox.scrollHeight;
  }

  async function sendMessage(prompt) {
    appendMessage("user", prompt);

    const payload = {
      prompt,
      history: Array.from(document.querySelectorAll(".message")).map((el) => {
        const role = el.classList.contains("user") ? "user" : "assistant";
        return { role, content: el.textContent };
      }),
    };

    try {
      const resp = await fetch(`${apiBaseUrl}/api/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!resp.ok) {
        const err = await resp.text();
        throw new Error(err || "Chat API error");
      }

      const data = await resp.json();
      appendMessage("assistant", data.reply);
    } catch (error) {
      appendMessage("assistant", "Oops - something went wrong. " + error.message);
    }
  }

  chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    const message = messageInput.value.trim();
    if (!message) return;
    messageInput.value = "";
    sendMessage(message);
  });
}
