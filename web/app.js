(() => {
  const $ = (id) => document.getElementById(id);
  const welcome = $("welcome"), chat = $("chat"), messagesEl = $("messages");
  const composer = $("composer"), input = $("messageInput"), sendButton = $("sendButton");
  const setupWarning = $("setupWarning"), accessPanel = $("accessPanel");
  const accessCodeInput = $("accessCode"), statusDot = $("statusDot"), statusLabel = $("statusLabel");
  let messages = [], accessCode = "", busy = false, toastTimer;

  function toast(message) {
    const el = $("toast");
    el.textContent = message;
    el.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove("show"), 3500);
  }
  function setStatus(label, online) {
    statusLabel.textContent = label;
    statusDot.style.background = online ? "var(--green)" : "#d6a15f";
  }
  function openChat() { welcome.hidden = true; chat.hidden = false; }
  function addMessage(role, text, error) {
    const node = document.createElement("div");
    node.className = "message " + role + (error ? " error" : "");
    const label = document.createElement("span");
    label.className = "message-label";
    label.textContent = role === "user" ? "VOS" : "JARVIS";
    const content = document.createElement("div");
    content.textContent = text;
    node.append(label, content);
    messagesEl.appendChild(node);
    messagesEl.scrollTop = messagesEl.scrollHeight;
    return node;
  }
  function setBusy(value) {
    busy = value;
    sendButton.disabled = value;
    sendButton.querySelector("span").textContent = value ? "Pensando" : "Enviar";
    input.disabled = value;
  }
  async function checkHealth() {
    try {
      const response = await fetch("/api/chat", { method: "GET", cache: "no-store" });
      if (!response.ok) throw new Error("No se encontró la función");
      const data = await response.json();
      accessPanel.hidden = !data.accessCodeRequired;
      setStatus("INTERFAZ ACTIVA", true);
      if (!data.apiConfigured) {
        setupWarning.hidden = false;
        setupWarning.textContent = "La web está publicada, pero falta OPENAI_API_KEY en las variables de entorno de Netlify para activar las respuestas.";
      } else {
        setupWarning.hidden = true;
      }
    } catch {
      setStatus("API NO DISPONIBLE", false);
      setupWarning.hidden = false;
      setupWarning.textContent = "La interfaz está cargada, pero no se pudo comprobar la función de servidor. Revisá el deploy de Netlify.";
    }
  }
  async function sendMessage(text) {
    const clean = text.trim();
    if (!clean || busy) return;
    openChat();
    messages.push({ role: "user", content: clean });
    addMessage("user", clean);
    input.value = "";
    input.style.height = "auto";
    const pending = addMessage("assistant", "Estoy revisando el contexto del kit...");
    pending.querySelector("div").classList.add("typing");
    setBusy(true);
    try {
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), 55000);
      let response;
      try {
        response = await fetch("/api/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json", "x-jarvis-access-code": accessCode },
          body: JSON.stringify({ messages }),
          signal: controller.signal
        });
      } finally { clearTimeout(timeout); }
      const data = await response.json().catch(() => ({}));
      pending.remove();
      if (!response.ok) {
        addMessage("assistant", data.error || "No se pudo completar la solicitud.", true);
        if (response.status === 401) { accessPanel.hidden = false; accessCodeInput.focus(); }
        if (response.status === 503) { setupWarning.hidden = false; setupWarning.textContent = data.error; }
        return;
      }
      const reply = typeof data.reply === "string" ? data.reply : "No recibí una respuesta válida.";
      messages.push({ role: "assistant", content: reply });
      addMessage("assistant", reply);
    } catch (error) {
      pending.remove();
      addMessage("assistant", error && error.name === "AbortError" ? "La solicitud tardó demasiado. Probá nuevamente." : "No pude conectar con Jarvis. Revisá la conexión e intentá otra vez.", true);
    } finally { setBusy(false); input.focus(); }
  }

  composer.addEventListener("submit", (event) => { event.preventDefault(); sendMessage(input.value); });
  input.addEventListener("input", () => { input.style.height = "auto"; input.style.height = Math.min(input.scrollHeight, 180) + "px"; });
  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) { event.preventDefault(); composer.requestSubmit(); }
  });
  document.querySelectorAll("[data-prompt]").forEach((button) => {
    button.addEventListener("click", () => sendMessage(button.dataset.prompt || ""));
  });
  $("newChat").addEventListener("click", () => {
    messages = [];
    messagesEl.replaceChildren();
    chat.hidden = true;
    welcome.hidden = false;
    input.value = "";
    input.focus();
  });
  $("unlockButton").addEventListener("click", () => {
    accessCode = accessCodeInput.value.trim();
    if (!accessCode) { toast("Ingresá el código de acceso."); return; }
    accessPanel.hidden = true;
    toast("Código ingresado. Ya podés enviar tu mensaje.");
  });
  accessCodeInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter") $("unlockButton").click();
  });
  checkHealth();
})();
