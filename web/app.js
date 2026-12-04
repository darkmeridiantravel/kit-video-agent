(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const welcome = $("welcome"), chat = $("chat"), messagesEl = $("messages");
  const composer = $("composer"), input = $("messageInput"), sendButton = $("sendButton");
  const setupWarning = $("setupWarning"), setupWarningText = $("setupWarningText");
  const accessPanel = $("accessPanel"), accessCodeInput = $("accessCode");
  const connectionPill = $("connectionPill"), connectionLabel = $("connectionLabel");
  const railApiStatus = $("railApiStatus"), railApiDot = $("railApiDot");
  const systemApiDot = $("systemApiDot"), systemApiText = $("systemApiText"), systemApiDetail = $("systemApiDetail");
  const views = { studio: $("viewStudio"), library: $("viewLibrary"), system: $("viewSystem") };
  const pageTitles = { studio: ["ESTUDIO", "Estudio creativo"], library: ["BIBLIOTECA", "Biblioteca del canal"], system: ["SISTEMA", "Estado del sistema"] };
  let messages = [], accessCode = "", busy = false, toastTimer;

  function toast(message) {
    const el = $("toast"); el.textContent = message; el.classList.add("show");
    clearTimeout(toastTimer); toastTimer = setTimeout(() => el.classList.remove("show"), 3200);
  }
  function setConnection(state, label, detail) {
    connectionPill.dataset.state = state; connectionLabel.textContent = label; railApiStatus.textContent = detail;
    railApiDot.className = "state-dot" + (state === "ready" ? " state-dot--ready" : state === "offline" ? " state-dot--error" : "");
    systemApiDot.className = "state-dot" + (state === "ready" ? " state-dot--ready" : state === "offline" ? " state-dot--error" : "");
    systemApiText.textContent = state === "ready" ? "La función de servidor responde y la clave de API está configurada." : state === "warning" ? "El sitio está activo, pero falta completar la conexión con OpenAI." : state === "offline" ? "No se pudo comprobar la función de servidor." : "Comprobando conexión con la función de servidor.";
    systemApiDetail.textContent = detail;
  }
  function setView(view) {
    if (!views[view]) return;
    Object.entries(views).forEach(([name, element]) => { element.hidden = name !== view; });
    document.querySelectorAll(".nav-link,.mobile-nav-link").forEach((button) => button.classList.toggle("is-active", button.dataset.view === view));
    $("breadcrumbCurrent").textContent = pageTitles[view][0]; $("pageTitle").textContent = pageTitles[view][1];
    if (view === "studio") { welcome.hidden = messages.length > 0; chat.hidden = messages.length === 0; }
  }
  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, (character) => ({ "&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;" })[character]);
  }
  function inlineMarkup(value) {
    return escapeHtml(value).replace(/\x60([^\x60]+)\x60/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/\*([^*\n]+)\*/g, "<em>$1</em>");
  }
  function renderRichText(value) {
    return String(value).split(/\n{2,}/).map((block) => {
      const trimmed = block.trim(); if (!trimmed) return "";
      const codeMatch = trimmed.match(/^\x60\x60\x60[\w-]*\n([\s\S]*?)\n?\x60\x60\x60$/);
      if (codeMatch) return "<pre><code>" + escapeHtml(codeMatch[1]) + "</code></pre>";
      const lines = trimmed.split("\n");
      if (/^### /.test(lines[0])) return "<h3>" + inlineMarkup(lines[0].slice(4)) + "</h3>" + (lines.length > 1 ? "<p>" + lines.slice(1).map(inlineMarkup).join("<br>") + "</p>" : "");
      if (/^## /.test(lines[0])) return "<h2>" + inlineMarkup(lines[0].slice(3)) + "</h2>" + (lines.length > 1 ? "<p>" + lines.slice(1).map(inlineMarkup).join("<br>") + "</p>" : "");
      if (lines.every((line) => /^\s*[-*]\s+/.test(line))) return "<ul>" + lines.map((line) => "<li>" + inlineMarkup(line.replace(/^\s*[-*]\s+/, "")) + "</li>").join("") + "</ul>";
      if (lines.every((line) => /^\s*\d+[.)]\s+/.test(line))) return "<ol>" + lines.map((line) => "<li>" + inlineMarkup(line.replace(/^\s*\d+[.)]\s+/, "")) + "</li>").join("") + "</ol>";
      if (lines.every((line) => /^\s*>/.test(line))) return "<blockquote>" + lines.map((line) => inlineMarkup(line.replace(/^\s*>\s?/, ""))).join("<br>") + "</blockquote>";
      return "<p>" + lines.map(inlineMarkup).join("<br>") + "</p>";
    }).join("");
  }
  function addMessage(role, text, options = {}) {
    const node = document.createElement("article"); node.className = "message message--" + role + (options.error ? " message--error" : "");
    const avatar = document.createElement("div"); avatar.className = "message-avatar"; avatar.textContent = role === "user" ? "DM" : "J"; avatar.setAttribute("aria-hidden", "true");
    const body = document.createElement("div"); body.className = "message-body";
    const meta = document.createElement("div"); meta.className = "message-meta";
    const name = document.createElement("span"); name.textContent = role === "user" ? "DARK MERIDIAN" : "JARVIS";
    const kind = document.createElement("span"); kind.textContent = options.error ? "AVISO" : role === "user" ? "SOLICITUD" : "DIRECTOR"; meta.append(name, kind);
    const bubble = document.createElement("div"); bubble.className = "message-bubble message-content";
    if (options.typing) { bubble.textContent = "Revisando el contexto del kit"; const dots = document.createElement("span"); dots.className = "typing-indicator"; dots.innerHTML = "<i></i><i></i><i></i>"; bubble.appendChild(dots); }
    else if (options.error) bubble.textContent = text;
    else bubble.innerHTML = renderRichText(text);
    body.append(meta, bubble);
    if (role === "assistant" && !options.typing && !options.error) {
      const actions = document.createElement("div"); actions.className = "message-actions";
      const copy = document.createElement("button"); copy.className = "message-action"; copy.type = "button"; copy.textContent = "Copiar respuesta"; copy.addEventListener("click", () => copyText(text)); actions.appendChild(copy); body.appendChild(actions);
    }
    node.append(avatar, body); messagesEl.appendChild(node); messagesEl.scrollTop = messagesEl.scrollHeight; return node;
  }
  async function copyText(text) {
    try {
      if (navigator.clipboard && window.isSecureContext) await navigator.clipboard.writeText(text);
      else { const temporary = document.createElement("textarea"); temporary.value = text; temporary.style.position = "fixed"; temporary.style.opacity = "0"; document.body.appendChild(temporary); temporary.select(); const copied = document.execCommand("copy"); temporary.remove(); if (!copied) throw new Error("copy unavailable"); }
      toast("Respuesta copiada.");
    } catch { toast("No se pudo copiar automáticamente. Seleccioná el texto y copialo manualmente."); }
  }
  function setBusy(value) { busy = value; sendButton.disabled = value; sendButton.querySelector("span").textContent = value ? "Pensando" : "Enviar"; input.disabled = value; }
  function updateSetupWarning(message) {
    setupWarning.hidden = !message; setupWarningText.textContent = message || "";
  }
  async function checkHealth() {
    try {
      const response = await fetch("/api/chat", { method:"GET", cache:"no-store" });
      if (!response.ok) throw new Error("Health endpoint unavailable");
      const data = await response.json(); accessPanel.hidden = !data.accessCodeRequired;
      if (data.apiConfigured) { setConnection("ready","API configurada","Conexión API configurada"); updateSetupWarning(""); }
      else { setConnection("warning","Configurar API","Falta OPENAI_API_KEY"); updateSetupWarning("La interfaz está publicada. Para activar las respuestas, agregá OPENAI_API_KEY en las variables de entorno de Netlify."); }
    } catch {
      setConnection("offline","Servidor sin respuesta","Función de servidor no verificada");
      updateSetupWarning("No se pudo comprobar la función de servidor. Revisá que Netlify haya publicado la carpeta netlify/functions.");
    }
  }
  function openStudioChat() { setView("studio"); welcome.hidden = true; chat.hidden = false; }
  async function sendMessage(value) {
    const text = value.trim(); if (!text || busy) return;
    openStudioChat(); messages.push({ role:"user", content:text }); addMessage("user",text);
    input.value = ""; input.style.height = "auto"; const pending = addMessage("assistant","",{typing:true}); setBusy(true);
    try {
      const controller = new AbortController(); const timeout = setTimeout(() => controller.abort(),55000); let response;
      try { response = await fetch("/api/chat",{method:"POST",headers:{"Content-Type":"application/json","x-jarvis-access-code":accessCode},body:JSON.stringify({messages}),signal:controller.signal}); }
      finally { clearTimeout(timeout); }
      const data = await response.json().catch(() => ({})); pending.remove();
      if (!response.ok) {
        addMessage("assistant",data.error || "No se pudo completar la solicitud.",{error:true});
        if (response.status === 401) { accessPanel.hidden = false; accessCodeInput.focus(); }
        if (response.status === 503) { updateSetupWarning(data.error || "Falta configurar la API."); setConnection("warning","Configurar API","Falta OPENAI_API_KEY"); }
        return;
      }
      const reply = typeof data.reply === "string" ? data.reply : "No recibí una respuesta válida.";
      messages.push({role:"assistant",content:reply}); addMessage("assistant",reply);
    } catch (error) {
      pending.remove(); addMessage("assistant",error && error.name === "AbortError" ? "La solicitud tardó demasiado y se canceló. Probá nuevamente." : "No pude conectar con Jarvis. Revisá la conexión e intentá otra vez.",{error:true});
    } finally { setBusy(false); input.focus(); }
  }
  function newConversation() {
    if (busy) { toast("Esperá a que termine la respuesta actual antes de iniciar otra conversación."); return; }
    messages = []; messagesEl.replaceChildren(); input.value = ""; input.style.height = "auto"; setView("studio"); welcome.hidden = false; chat.hidden = true; input.focus();
  }
  document.querySelectorAll("[data-view]").forEach((button) => button.addEventListener("click",() => { if (views[button.dataset.view]) setView(button.dataset.view); }));
  document.querySelectorAll("[data-prompt]").forEach((button) => button.addEventListener("click",() => sendMessage(button.dataset.prompt || "")));
  composer.addEventListener("submit",(event) => { event.preventDefault(); sendMessage(input.value); });
  input.addEventListener("input",() => { input.style.height = "auto"; input.style.height = Math.min(input.scrollHeight,170) + "px"; });
  input.addEventListener("keydown",(event) => { if (event.key === "Enter" && !event.shiftKey) { event.preventDefault(); composer.requestSubmit(); } });
  $("newChatButton").addEventListener("click",newConversation); $("topbarNewChat").addEventListener("click",newConversation); $("clearChat").addEventListener("click",newConversation);
  $("unlockButton").addEventListener("click",() => { accessCode = accessCodeInput.value.trim(); if (!accessCode) { toast("Ingresá el código de acceso."); return; } accessPanel.hidden = true; toast("Código ingresado. Ya podés enviar tu mensaje."); });
  accessCodeInput.addEventListener("keydown",(event) => { if (event.key === "Enter") $("unlockButton").click(); });
  document.addEventListener("keydown",(event) => { const isMac = navigator.platform && /Mac|iPhone|iPad/.test(navigator.platform); if ((isMac ? event.metaKey : event.ctrlKey) && event.key.toLowerCase() === "k") { event.preventDefault(); newConversation(); } });
  const art = document.querySelector(".hero-art");
  if (art && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    art.addEventListener("pointermove",(event) => { const rect = art.getBoundingClientRect(); const x = (event.clientX - rect.left) / rect.width - .5; const y = (event.clientY - rect.top) / rect.height - .5; art.style.setProperty("--compass-x",(x*9).toFixed(1)+"px"); art.style.setProperty("--compass-y",(y*7).toFixed(1)+"px"); });
    art.addEventListener("pointerleave",() => { art.style.setProperty("--compass-x","0px"); art.style.setProperty("--compass-y","0px"); });
  }
  setView("studio"); checkHealth();
})();
