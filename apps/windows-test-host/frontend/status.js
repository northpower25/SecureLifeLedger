const loadState = document.querySelector("#load-state");
const components = document.querySelector("#components");
const refresh = document.querySelector("#refresh");

function statusClass(status) {
  return status.toLowerCase().replaceAll("_", "-");
}

function renderComponent(component) {
  const article = document.createElement("article");
  article.className = "component";

  const title = document.createElement("h3");
  title.textContent = component.name;

  const status = document.createElement("span");
  status.className = `badge ${statusClass(component.status)}`;
  status.textContent = component.status;

  const detail = document.createElement("p");
  detail.textContent = component.detail;

  article.append(title, status, detail);
  return article;
}

async function loadHostStatus() {
  loadState.textContent = "Hoststatus wird geladen …";
  components.replaceChildren();
  try {
    const status = await window.__TAURI__.core.invoke("get_host_status");
    components.replaceChildren(...status.map(renderComponent));
    loadState.textContent = `${status.length} Komponenten geprüft.`;
  } catch (error) {
    loadState.textContent =
      "Hoststatus nicht verfügbar: Die lokale Tauri-Schnittstelle konnte nicht gelesen werden.";
    console.error(error);
  }
}

refresh.addEventListener("click", loadHostStatus);
loadHostStatus();
