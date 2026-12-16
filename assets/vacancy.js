// One date supplies both the label and the last day of visibility in Warsaw.
(() => {
  const record = document.getElementById("vacancy-record");
  const notice = record.content.querySelector(".group-vacancy").cloneNode(true);
  const time = notice.querySelector("time");
  const deadline = time.dateTime;
  const day = new Date(deadline + "T00:00:00Z");
  if (Number.isNaN(day.getTime()) || day.toISOString().slice(0, 10) !== deadline) return;
  time.textContent = day.toLocaleDateString("en-GB", { dateStyle: "long", timeZone: "UTC" });

  // Use the Warsaw calendar even when the visitor is in another time zone.
  const warsaw = new Intl.DateTimeFormat("en-GB", {
    timeZone: "Europe/Warsaw", year: "numeric", month: "2-digit", day: "2-digit"
  });
  const hour = 3600000;
  let timer;
  function refresh() {
    clearTimeout(timer);
    const now = new Date();
    const parts = Object.fromEntries(warsaw.formatToParts(now).map(p => [p.type, p.value]));
    const today = [parts.year, parts.month, parts.day].join("-");
    if (today > deadline) {
      notice.remove();
      return;
    }
    if (!notice.isConnected) record.after(notice);
    // Warsaw midnight falls on a UTC hour boundary in both winter and summer.
    timer = setTimeout(refresh, hour - now.getTime() % hour);
  }
  refresh();
  window.addEventListener("pageshow", refresh);
  document.addEventListener("visibilitychange", refresh);
})();
