"use strict";

const replays = JSON.parse(document.getElementById("pulse-data").textContent);
document.querySelectorAll(".pulse-replay[data-run]").forEach(replay => {
  mountReplay(replay, replays[replay.dataset.run]);
});

function mountReplay(replay, { width, height, grid, durations, events = [] }) {
  const poster = replay.querySelector("img");
  const canvas = document.createElement("canvas");
  canvas.className = "pulse-chart";
  canvas.width = width;
  canvas.height = height;
  canvas.setAttribute("aria-hidden", "true");
  canvas.hidden = true;
  const context = canvas.getContext("2d");
  if (!context) return;
  poster.after(canvas);

  const controls = document.createElement("div");
  controls.className = "pulse-controls";
  const button = document.createElement("button");
  button.type = "button";
  button.className = "pulse-play";
  button.textContent = "Play";
  const slider = document.createElement("input");
  slider.id = "timeline-" + replay.dataset.run;
  slider.type = "range";
  slider.min = 0;
  slider.max = durations.length - 1;
  slider.step = 1;
  slider.value = 0;
  slider.setAttribute("aria-label", "Timeline for " + poster.alt);
  slider.setAttribute("aria-valuetext", "Frame 1 of " + durations.length);
  const error = document.createElement("p");
  error.className = "pulse-error";
  error.setAttribute("role", "status");
  error.hidden = true;
  const timelineControls = document.createElement("div");
  timelineControls.className = "pulse-timeline";
  const milestones = new Map();
  if (events.length) {
    const markers = document.createElement("div");
    markers.className = "pulse-milestones";
    markers.setAttribute("role", "group");
    markers.setAttribute("aria-label", "Key moments");
    for (const event of events) {
      const marker = document.createElement("button");
      marker.type = "button";
      marker.className = "pulse-milestone";
      marker.dataset.kind = event.kind;
      marker.style.left = (event.frame / (durations.length - 1) * 100) + "%";
      marker.title = event.label;
      marker.setAttribute("aria-label", "Jump to " + event.label);
      marker.addEventListener("click", () => {
        pause();
        show(event.frame);
      });
      markers.append(marker);
      milestones.set(event.frame, marker);
    }
    timelineControls.append(markers);
  }
  timelineControls.append(slider);
  controls.append(button, timelineControls);
  replay.append(controls, error);

  const framesPerSheet = grid * grid;
  const sheets = new Map();
  const sheetURL = new URL(poster.src);
  let version = 0;
  let playing = false;
  let timer;

  function loadSheet(index) {
    if (sheets.has(index)) return sheets.get(index);
    const image = new Image();
    const url = new URL(sheetURL);
    url.pathname = url.pathname.replace(/-poster\.webp$/, "-" + index + ".webp");
    const decoded = new Promise((resolve, reject) => {
      image.onload = () => resolve(image);
      image.onerror = reject;
      image.src = url.href;
    }).catch(error => {
      if (sheets.get(index) === decoded) sheets.delete(index);
      throw error;
    });
    sheets.set(index, decoded);
    if (sheets.size > 2) sheets.delete(sheets.keys().next().value);
    return decoded;
  }

  function pause() {
    playing = false;
    button.textContent = "Play";
    clearTimeout(timer);
  }

  async function show(index) {
    const currentVersion = ++version;
    slider.value = index;
    const current = milestones.get(index);
    const frameDescription = "Frame " + (index + 1) + " of " + durations.length;
    slider.setAttribute("aria-valuetext", current ? current.title + ", " + frameDescription : frameDescription);
    for (const marker of milestones.values()) {
      if (marker === current) marker.setAttribute("aria-current", "step");
      else marker.removeAttribute("aria-current");
    }
    error.hidden = true;
    const sheetIndex = Math.floor(index / framesPerSheet);

    try {
      const image = await loadSheet(sheetIndex);
      if (currentVersion !== version) return;
      const cell = index % framesPerSheet;
      const x = cell % grid * width;
      const y = Math.floor(cell / grid) * height;
      context.drawImage(image, x, y, width, height, 0, 0, width, height);
      canvas.hidden = false;
    } catch {
      if (currentVersion !== version) return;
      pause();
      error.textContent = "This frame could not load. Try again.";
      error.hidden = false;
      return;
    }

    if (playing) {
      const next = (index + 1) % durations.length;
      const nextSheet = Math.floor(((index + 3) % durations.length) / framesPerSheet);
      if (nextSheet !== sheetIndex) loadSheet(nextSheet).catch(() => {});
      timer = setTimeout(() => show(next), durations[index]);
    }
  }

  button.addEventListener("click", () => {
    if (playing) {
      pause();
    } else {
      playing = true;
      button.textContent = "Pause";
      const current = slider.valueAsNumber;
      show(current === durations.length - 1 ? 0 : current);
    }
  });
  slider.addEventListener("input", () => {
    pause();
    show(slider.valueAsNumber);
  });
}
