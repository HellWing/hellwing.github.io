// The complete list and every per-paper link work without JavaScript.
const tools = document.querySelector(".paper-tools");
const query = document.getElementById("paper-query");
const type = document.getElementById("paper-type");
const clear = document.getElementById("paper-reset");
const statusLine = document.getElementById("paper-count");
const normalize = text => text.toLowerCase().normalize("NFD")
  .replace(/\p{M}/gu, "").replaceAll("ł", "l").replaceAll("ı", "i");

const papers = Array.from(document.querySelectorAll("#refs .csl-entry"), row => ({
  row,
  kind: row.dataset.kind,
  year: row.querySelector(".paper-kind strong").textContent,
  text: normalize([row.textContent, row.dataset.authors, row.dataset.doi, row.id,
    ...Array.from(row.querySelectorAll("a"), link => link.getAttribute("href"))].join(" "))
}));

for (const kind of [...new Set(papers.map(paper => paper.kind))].sort()) {
  type.add(new Option(kind, kind));
}

function filter() {
  const words = normalize(query.value).trim().split(/\s+/);
  let count = 0;
  for (const {row, kind, year, text} of papers) {
    row.hidden = (type.value !== "" && kind !== type.value) ||
      !words.every(word => /^(19|20)\d{2}$/.test(word) ? year === word : text.includes(word));
    if (!row.hidden) count++;
  }
  statusLine.textContent = count === 0 ? "No matches. Try a surname or clear the filters." :
    count === papers.length ? `${count} records` : `${count} of ${papers.length} records`;
  clear.disabled = !query.value && !type.value;
}

function reset() {
  query.value = type.value = "";
  filter();
}

// An incoming link or history navigation can target a filtered-out row.
function revealTarget() {
  const row = document.querySelector("#refs :target")?.closest(".csl-entry");
  if (row?.hidden) {
    reset();
    row.scrollIntoView();
  }
}

query.addEventListener("input", filter);
type.addEventListener("change", filter);
clear.addEventListener("click", () => { reset(); query.focus(); });
window.addEventListener("hashchange", revealTarget);
window.addEventListener("pageshow", () => { filter(); revealTarget(); });
tools.hidden = false;
filter();
revealTarget();
