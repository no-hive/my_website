"use strict";

const pulseRuns = JSON.parse(document.getElementById("pulse-data").textContent);
const groupLabels = ["Ordinary", "Lower-tip test", "High-tip test"];
const groupColors = ["ordinary", "lower-tip", "high-tip"];
const formatCount = new Intl.NumberFormat("en-US");
const formatFee = new Intl.NumberFormat("en-US", { maximumFractionDigits: 4 });
const formatGwei = new Intl.NumberFormat("en-US", { maximumFractionDigits: 3 });

function timeLabel(seconds) {
  return Math.floor(seconds / 60) + ":" + String(seconds % 60).padStart(2, "0");
}

function feeRange(points) {
  if (!points.length) return "—";
  const fees = points.map(([, fee]) => fee / 10000);
  const low = formatFee.format(Math.min(...fees)) + "%";
  const high = formatFee.format(Math.max(...fees)) + "%";
  return low === high ? low : low + "–" + high;
}

function renderReplay(root) {
  const { frames, start } = pulseRuns[root.dataset.run];
  const showGas = root.dataset.run === "congestion";
  const hasLargeSwap = frames.some(frame => frame.large);
  const present = groupLabels.map((_, group) => frames.some(frame => frame.points.some(point => point[0] === group)));
  const id = "timeline-" + root.dataset.run;

  root.innerHTML = '<ul class="pulse-legend" aria-label="Chart legend"></ul>' +
    '<canvas class="pulse-chart" aria-hidden="true"></canvas>' +
    '<div class="pulse-controls">' +
    '<label for="' + id + '">Timeline <output for="' + id + '"></output></label>' +
    '<input type="range" id="' + id + '" step="1">' +
    (start ? '<label class="pulse-early"><input type="checkbox"> Include early blocks</label>' : "") +
    '</div><dl class="pulse-readout" aria-label="Selected block metrics"></dl>';

  const legend = root.querySelector(".pulse-legend");
  const canvas = root.querySelector("canvas");
  const ctx = canvas.getContext("2d");
  const slider = root.querySelector('input[type="range"]');
  const early = root.querySelector('input[type="checkbox"]');
  const output = root.querySelector("output");
  const readout = root.querySelector(".pulse-readout");
  const style = getComputedStyle(root);
  const color = name => style.getPropertyValue("--" + name).trim();
  let firstIndex = start;

  function addKey(label, name, shape = "") {
    const item = document.createElement("li");
    const key = document.createElement("span");
    key.className = "pulse-key " + shape;
    key.style.setProperty("--key", color(name));
    item.append(key, label);
    legend.append(item);
  }
  for (const [group, label] of groupLabels.entries()) {
    if (present[group]) addKey(label + " swap", groupColors[group]);
  }
  if (hasLargeSwap) addKey("Final large swap", "plot-fg", "diamond");
  if (showGas) {
    addKey("Base fee", "base-fee", "line");
    addKey("Median ordinary tip", "ordinary", "line");
  }

  const metrics = new Map();
  function addMetric(label) {
    const field = document.createElement("div");
    const title = document.createElement("dt");
    const value = document.createElement("dd");
    title.textContent = label;
    field.append(title, value);
    readout.append(field);
    metrics.set(label, value);
  }
  for (const label of ["Phase", "Completed / attempted", "Typical tip", "Base fee", "Median ordinary tip"]) {
    addMetric(label);
  }
  for (const [group, label] of groupLabels.entries()) {
    if (present[group]) addMetric(label + " fees");
  }

  slider.min = firstIndex;
  slider.max = frames.length - 1;
  slider.value = firstIndex;
  slider.addEventListener("input", update);
  if (early) {
    early.addEventListener("change", () => {
      firstIndex = early.checked ? 0 : start;
      slider.min = firstIndex;
      if (slider.valueAsNumber < firstIndex) slider.value = firstIndex;
      update();
    });
  }

  function update() {
    const index = slider.valueAsNumber;
    const frame = frames[index];
    const time = timeLabel(frame.seconds);
    output.textContent = "Block " + frame.block + " · " + time;
    slider.setAttribute("aria-valuetext", "Block " + frame.block + ", simulated time " + time + ", " + frame.phase);
    const gwei = value => value === null ? "—" : formatGwei.format(value) + " gwei";
    const values = [
      frame.phase,
      formatCount.format(frame.completed) + " / " + formatCount.format(frame.attempted),
      gwei(frame.reference),
      gwei(frame.base),
      gwei(frame.tip),
      ...present.flatMap((active, group) => {
        if (!active) return [];
        const points = frame.points.filter(point => point[0] === group);
        const count = points.reduce((total, point) => total + point[2], 0);
        return [count ? feeRange(points) + " · " + formatCount.format(count) : "—"];
      }),
    ];
    Array.from(metrics.values()).forEach((node, i) => { node.textContent = values[i]; });
    draw(index);
  }

  function draw(index) {
    const width = canvas.clientWidth;
    const height = canvas.clientHeight;
    if (!width || !height) return;
    const ratio = Math.min(window.devicePixelRatio || 1, 2);
    const pixelWidth = Math.round(width * ratio);
    const pixelHeight = Math.round(height * ratio);
    if (canvas.width !== pixelWidth || canvas.height !== pixelHeight) {
      canvas.width = pixelWidth;
      canvas.height = pixelHeight;
    }
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    ctx.clearRect(0, 0, width, height);

    const left = 43;
    const right = width - 10;
    const top = 24;
    const bottom = height - 25;
    const feeBottom = showGas ? bottom - 88 : bottom;
    const gasTop = feeBottom + 35;
    const scale = (right - left) / (frames.length - firstIndex);
    const x = i => left + (i - firstIndex + 0.5) * scale;
    const feeY = fee => feeBottom - (fee / 10000 + 0.25) / 12.25 * (feeBottom - top);
    const gasY = value => bottom - value / 100 * (bottom - gasTop);

    function line(x1, y1, x2, y2, stroke) {
      ctx.beginPath();
      ctx.moveTo(x1, y1);
      ctx.lineTo(x2, y2);
      ctx.strokeStyle = stroke;
      ctx.stroke();
    }
    ctx.font = "11px system-ui";
    ctx.fillStyle = color("plot-fg");
    ctx.fillText("Pool fee (%)", left, 12);
    if (showGas) ctx.fillText("Gas price (gwei)", left, gasTop - 9);
    ctx.textAlign = "right";
    ctx.textBaseline = "middle";
    for (const fee of [0, 2, 4, 6, 8, 10, 12]) {
      const y = feeY(fee * 10000);
      line(left, y, right, y, color("plot-grid"));
      ctx.fillText(fee, left - 7, y);
    }
    if (showGas) {
      for (const value of [0, 50, 100]) {
        const y = gasY(value);
        line(left, y, right, y, color("plot-grid"));
        ctx.fillText(value, left - 7, y);
      }
    }

    ctx.textAlign = "center";
    const tickCount = width < 400 ? 3 : 5;
    for (let tick = 0; tick <= tickCount; tick++) {
      const frameIndex = firstIndex + Math.round(tick / tickCount * (frames.length - 1 - firstIndex));
      const labelX = Math.min(right - 12, x(frameIndex));
      ctx.fillText(timeLabel(frames[frameIndex].seconds), labelX, bottom + 14);
      line(x(frameIndex), top, x(frameIndex), feeBottom, color("plot-grid"));
      if (showGas) line(x(frameIndex), gasTop, x(frameIndex), bottom, color("plot-grid"));
    }

    ctx.fillStyle = "rgba(128, 170, 255, .15)";
    ctx.fillRect(x(index) - scale / 2, top, Math.max(2, scale), feeBottom - top);
    if (showGas) ctx.fillRect(x(index) - scale / 2, gasTop, Math.max(2, scale), bottom - gasTop);
    for (let i = firstIndex; i < frames.length; i++) {
      const frame = frames[i];
      const atFee = new Map();
      for (const point of frame.points) {
        const fee = point[1];
        if (!atFee.has(fee)) atFee.set(fee, []);
        atFee.get(fee).push(point);
      }
      ctx.globalAlpha = i <= index ? 0.95 : 0.22;
      for (const points of atFee.values()) {
        for (const [lane, [group, fee, count]] of points.entries()) {
          const pitch = scale / points.length;
          const center = x(i) + (lane - (points.length - 1) / 2) * pitch;
          const y = feeY(fee);
          const radius = Math.min(1.3 + Math.sqrt(count) * .36, Math.max(.55, pitch * .45));
          ctx.beginPath();
          ctx.arc(center, y, radius, 0, 2 * Math.PI);
          ctx.fillStyle = color(groupColors[group]);
          ctx.fill();
          if (frame.large && frame.large[0] === group && frame.large[1] === fee) {
            const size = 5;
            ctx.beginPath();
            ctx.moveTo(center, y - size);
            ctx.lineTo(center + size, y);
            ctx.lineTo(center, y + size);
            ctx.lineTo(center - size, y);
            ctx.closePath();
            ctx.strokeStyle = color("plot-fg");
            ctx.stroke();
          }
        }
      }
    }
    ctx.globalAlpha = 1;

    if (showGas) {
      for (const [metric, swatch] of [["base", "base-fee"], ["tip", "ordinary"]]) {
        for (let i = firstIndex; i < frames.length; i++) {
          const value = frames[i][metric];
          if (value === null) continue;
          const y = gasY(value);
          const edge = x(i) + scale / 2;
          ctx.globalAlpha = i <= index ? 1 : .35;
          line(x(i) - scale / 2, y, edge, y, color(swatch));
          if (i + 1 < frames.length && frames[i + 1][metric] !== null) {
            line(edge, y, edge, gasY(frames[i + 1][metric]), color(swatch));
          }
        }
      }
      ctx.globalAlpha = 1;
      line(x(index), gasTop, x(index), bottom, color("plot-fg"));
    }
    line(x(index), top, x(index), feeBottom, color("plot-fg"));
  }

  new ResizeObserver(() => draw(slider.valueAsNumber)).observe(canvas);
  update();
}

document.querySelectorAll(".pulse-replay[data-run]").forEach(renderReplay);
