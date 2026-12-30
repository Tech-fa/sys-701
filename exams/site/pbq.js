/** Performance-based questions: match, order, short blanks, a simulated prompt, and a firewall diagram. */

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text != null) node.textContent = text;
  return node;
}

function hash(text) {
  let value = 2166136261;
  for (const char of text) {
    value ^= char.codePointAt(0);
    value = Math.imul(value, 16777619);
  }
  return value >>> 0;
}

function byStableKey(seed) {
  return (a, b) => hash(`${seed}:${a}`) - hash(`${seed}:${b}`);
}

function shuffle(ids, seed) {
  const order = ids.slice();
  let state = seed || 1;
  for (let index = order.length - 1; index > 0; index -= 1) {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    const swap = state % (index + 1);
    [order[index], order[swap]] = [order[swap], order[index]];
  }
  return order;
}

function canon(value, mode) {
  const raw = String(value || "").trim().toLowerCase();
  if (mode === "money") return raw.replace(/[$,\s]/g, "").replace(/\.00$/, "").replace(/[^0-9.]/g, "").replace(/\.00$/, "");
  return raw.replace(/[^a-z0-9]/g, "");
}

function blankCorrect(blank, value) {
  const got = canon(value, blank.mode);
  if (!got) return false;
  if (blank.mode === "yesno") {
    const negative = got === "n" || got.startsWith("no") || got.startsWith("reject") || got.includes("notjustif") || got.includes("unjustif");
    const wantNo = canon(blank.accept[0], "yesno").startsWith("no");
    return wantNo ? negative && !got.startsWith("yes") : got.startsWith("yes") || got.includes("justif");
  }
  return blank.accept.some((answer) => canon(answer, blank.mode) === got);
}

function commandHits(pattern, command) {
  return new RegExp(pattern, "i").test(String(command || "").trim());
}

export function preparePbq(question, state) {
  const spec = question.pbq;
  if (!spec) return null;
  const rev = spec.rev || 1;
  if (state.pbq && (state.pbq.kind !== spec.kind || state.pbq.rev !== rev)) {
    state.submitted = false;
    state.correct = null;
    state.pbq = null;
  }
  if (state.submitted && !state.pbq) {
    state.submitted = false;
    state.correct = null;
  }
  if (!state.pbq || state.pbq.kind !== spec.kind) {
    const work = { kind: spec.kind, rev, selected: null };
    if (spec.kind === "match" || spec.kind === "network") work.placement = {};
    if (spec.kind === "network") work.rules = {};
    if (spec.kind === "blanks") work.values = {};
    if (spec.kind === "terminal") {
      work.history = [];
      work.draft = "";
    }
    if (spec.kind === "order") {
      const ids = spec.steps.map((step) => step.id);
      let order = shuffle(ids, hash(question.id));
      if (order.join("|") === ids.join("|") && order.length > 1) [order[0], order[1]] = [order[1], order[0]];
      work.order = order;
    }
    state.pbq = work;
  }
  return state.pbq;
}

export function pbqIncomplete(question, state) {
  const spec = question.pbq;
  const work = state.pbq;
  if (!spec || !work) return "";
  if (spec.kind === "match" && spec.items.some((item) => !work.placement[item.id])) return "Place every item before submitting.";
  if (spec.kind === "blanks" && spec.blanks.some((blank) => !String(work.values[blank.id] || "").trim())) return "Fill every blank before submitting.";
  if (spec.kind === "terminal" && !work.history.length) return "Use the prompt before submitting.";
  if (spec.kind === "network") {
    if (spec.nodes.some((node) => !work.placement[node.id])) return "Place every system before submitting.";
    if (spec.rules.some((rule) => !work.rules[rule.id])) return "Set every firewall rule before submitting.";
  }
  return "";
}

export function gradePbq(question, state) {
  const spec = question.pbq;
  const work = state.pbq;
  if (spec.kind === "match") return spec.items.every((item) => work.placement[item.id] === item.bin);
  if (spec.kind === "order") return work.order.join("|") === spec.steps.map((step) => step.id).join("|");
  if (spec.kind === "blanks") return spec.blanks.every((blank) => blankCorrect(blank, work.values[blank.id]));
  if (spec.kind === "terminal") {
    return spec.require.every((req) => work.history.some((line) => commandHits(req.pattern, line.command)));
  }
  if (spec.kind === "network") {
    const placed = spec.nodes.every((node) => work.placement[node.id] === node.zone);
    const ruled = spec.rules.every((rule) => work.rules[rule.id] === rule.answer);
    return placed && ruled;
  }
  return false;
}

function correctLines(question) {
  const spec = question.pbq;
  if (spec.kind === "match") {
    return spec.items.map((item) => `${item.text} → ${spec.bins.find((bin) => bin.id === item.bin).label}`);
  }
  if (spec.kind === "order") return spec.steps.map((step, index) => `${index + 1}. ${step.text}`);
  if (spec.kind === "blanks") return spec.blanks.map((blank) => `${blank.label}: ${blank.accept[0]}`);
  if (spec.kind === "terminal") return spec.require.map((req) => req.label);
  return [
    ...spec.nodes.map((node) => `${node.text} → ${spec.zones.find((zone) => zone.id === node.zone).label}`),
    ...spec.rules.map((rule) => `${rule.label}: ${rule.answer}`),
  ];
}

export function renderPbqResult(question, state) {
  const box = el("div", `result ${state.correct ? "result-correct" : "result-wrong"}`);
  box.setAttribute("role", "status");
  box.append(el("h2", null, state.correct ? "Correct" : "Incorrect"));
  if (!state.correct) {
    box.append(el("p", "model", "Correct arrangement"));
    const list = el("ul", "points");
    correctLines(question).forEach((line) => list.append(el("li", null, line)));
    box.append(list);
  }
  box.append(el("p", "explain", question.explanation));
  return box;
}

function placeSelected(work, binId, onChange) {
  if (!work.selected) return;
  if (binId) work.placement[work.selected] = binId;
  else delete work.placement[work.selected];
  work.selected = null;
  onChange();
}

function makeChip(work, item, locked, tone, onChange) {
  const button = el("button", `chip${work.selected === item.id ? " is-selected" : ""}${tone ? ` ${tone}` : ""}`, item.text);
  button.type = "button";
  button.disabled = locked;
  button.draggable = !locked;
  button.addEventListener("click", (event) => {
    event.stopPropagation();
    if (locked) return;
    if (work.selected === item.id) {
      delete work.placement[item.id];
      work.selected = null;
    } else {
      work.selected = item.id;
    }
    onChange();
  });
  button.addEventListener("dragstart", (event) => {
    event.dataTransfer.setData("text/plain", item.id);
    event.dataTransfer.effectAllowed = "move";
    work.selected = item.id;
  });
  return button;
}

function dropZone(node, onId) {
  node.addEventListener("dragover", (event) => {
    event.preventDefault();
    node.classList.add("is-over");
  });
  node.addEventListener("dragleave", () => node.classList.remove("is-over"));
  node.addEventListener("drop", (event) => {
    event.preventDefault();
    node.classList.remove("is-over");
    const id = event.dataTransfer.getData("text/plain");
    if (id) onId(id);
  });
}

function renderMatch(spec, work, locked, onChange) {
  const placeButton = (label, binId) => {
    const button = el("button", "bin-label", label);
    button.type = "button";
    button.disabled = locked;
    button.addEventListener("click", (event) => {
      event.stopPropagation();
      placeSelected(work, binId, onChange);
    });
    return button;
  };
  const board = el("div", "match-board");
  const tray = el("div", "tray");
  tray.append(placeButton("Items", ""));
  const unplaced = spec.items.filter((item) => !work.placement[item.id]).sort((a, b) => byStableKey("tray")(a.id, b.id));
  if (!unplaced.length) tray.append(el("p", "empty", "Every item is placed."));
  unplaced.forEach((item) => tray.append(makeChip(work, item, locked, "", onChange)));
  tray.addEventListener("click", () => placeSelected(work, "", onChange));
  dropZone(tray, (id) => {
    work.selected = id;
    placeSelected(work, "", onChange);
  });

  const bins = el("div", "bins");
  spec.bins.forEach((bin) => {
    const column = el("section", "bin");
    column.append(placeButton(bin.label, bin.id));
    const placed = spec.items.filter((item) => work.placement[item.id] === bin.id);
    if (!placed.length) column.append(el("p", "empty", "Drop here"));
    placed.forEach((item) => {
      const tone = !locked ? "" : item.bin === bin.id ? "is-correct" : "is-wrong";
      column.append(makeChip(work, item, locked, tone, onChange));
    });
    column.addEventListener("click", () => placeSelected(work, bin.id, onChange));
    dropZone(column, (id) => {
      work.selected = id;
      placeSelected(work, bin.id, onChange);
    });
    bins.append(column);
  });
  board.append(tray, bins);
  return board;
}

function renderOrder(spec, work, locked, onChange) {
  const list = el("ol", "order");
  work.order.forEach((id, index) => {
    const step = spec.steps.find((entry) => entry.id === id);
    const correctAt = spec.steps.findIndex((entry) => entry.id === id);
    const tone = locked ? (correctAt === index ? "is-correct" : "is-wrong") : "";
    const row = el("li", tone);
    row.draggable = !locked;
    row.append(el("span", "pos", String(index + 1)));
    row.append(el("span", "order-text", step.text));
    const controls = el("span", "order-controls");
    const up = el("button", "tiny", "Up");
    const down = el("button", "tiny", "Down");
    up.type = "button";
    down.type = "button";
    up.disabled = locked || index === 0;
    down.disabled = locked || index === work.order.length - 1;
    up.setAttribute("aria-label", `Move earlier: ${step.text}`);
    down.setAttribute("aria-label", `Move later: ${step.text}`);
    const move = (to) => {
      const [item] = work.order.splice(index, 1);
      work.order.splice(to, 0, item);
      onChange();
    };
    up.addEventListener("click", () => move(index - 1));
    down.addEventListener("click", () => move(index + 1));
    controls.append(up, down);
    row.append(controls);
    row.addEventListener("dragstart", (event) => {
      event.dataTransfer.setData("text/plain", id);
      event.dataTransfer.effectAllowed = "move";
    });
    row.addEventListener("dragover", (event) => event.preventDefault());
    row.addEventListener("drop", (event) => {
      event.preventDefault();
      const from = event.dataTransfer.getData("text/plain");
      const origin = work.order.indexOf(from);
      const target = work.order.indexOf(id);
      if (origin < 0 || target < 0 || origin === target) return;
      const [item] = work.order.splice(origin, 1);
      work.order.splice(target, 0, item);
      onChange();
    });
    list.append(row);
  });
  return list;
}

function renderBlanks(spec, work, locked, onChange) {
  const form = el("div", "blanks");
  spec.blanks.forEach((blank) => {
    const label = el("label", "blank");
    label.append(el("span", null, blank.label));
    const input = document.createElement("input");
    input.value = work.values[blank.id] || "";
    input.disabled = locked;
    input.autocomplete = "off";
    input.spellCheck = false;
    input.setAttribute("aria-label", blank.label);
    if (locked) input.classList.add(blankCorrect(blank, work.values[blank.id]) ? "is-correct" : "is-wrong");
    input.addEventListener("input", () => {
      work.values[blank.id] = input.value;
      onChange({ saveOnly: true });
    });
    label.append(input);
    form.append(label);
  });
  return form;
}

function renderTerminal(spec, work, locked, onChange) {
  const shell = el("div", "terminal");
  shell.setAttribute("role", "log");
  shell.setAttribute("aria-label", "Simulated command prompt");
  if (!work.history.length) shell.append(el("p", "term-line", `${spec.prompt} type help`));
  work.history.forEach((line) => {
    const typed = el("p", "term-line");
    typed.append(el("span", "prompt", spec.prompt));
    typed.append(document.createTextNode(` ${line.command}`));
    shell.append(typed, el("pre", "term-out", line.output));
  });
  const form = el("form", "term-form");
  const prompt = el("label", "prompt", spec.prompt);
  const input = document.createElement("input");
  input.dataset.terminalInput = "true";
  input.value = work.draft || "";
  input.disabled = locked;
  input.autocomplete = "off";
  input.spellCheck = false;
  input.setAttribute("aria-label", "Command");
  prompt.append(input);
  form.append(prompt);
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const command = input.value.trim();
    if (!command || locked) return;
    const match = spec.responses.find((row) => commandHits(row.pattern, command));
    work.history.push({ command, output: match ? match.output : spec.unknown });
    work.draft = "";
    onChange();
    const next = document.querySelector("[data-terminal-input]");
    if (next) next.focus();
  });
  input.addEventListener("input", () => {
    work.draft = input.value;
    onChange({ saveOnly: true });
  });
  shell.append(form);
  return shell;
}

function renderNetwork(spec, work, locked, onChange) {
  const board = renderMatch(
    { bins: spec.zones, items: spec.nodes.map((node) => ({ ...node, bin: node.zone })) },
    work,
    locked,
    onChange,
  );
  board.querySelector(".bin-label").textContent = "Systems";
  const rules = el("div", "rules");
  rules.append(el("h3", "bin-label", "Firewall rules"));
  spec.rules.forEach((rule) => {
    const row = el("div", "rule");
    row.append(el("p", null, rule.label));
    const choice = el("div", "segment");
    ["allow", "deny"].forEach((value) => {
      const button = el("button", "tiny", value === "allow" ? "Allow" : "Deny");
      button.type = "button";
      button.disabled = locked;
      button.setAttribute("aria-pressed", work.rules[rule.id] === value ? "true" : "false");
      if (locked && work.rules[rule.id] === value) button.classList.add(value === rule.answer ? "is-correct" : "is-wrong");
      button.addEventListener("click", () => {
        work.rules[rule.id] = value;
        onChange();
      });
      choice.append(button);
    });
    row.append(choice);
    rules.append(row);
  });
  const wrap = el("div", "network");
  wrap.append(board, rules);
  return wrap;
}

export function renderPbq(question, state, onChange) {
  const spec = question.pbq;
  const work = state.pbq;
  const locked = state.submitted;
  const wrap = el("div", "pbq");
  wrap.append(el("p", "kicker", "Performance-based question"));
  wrap.append(el("p", "task", spec.instruction));
  if (!locked && (spec.kind === "match" || spec.kind === "network")) {
    wrap.append(el("p", "howto", "Select an item, then select a column. Select a placed item again to return it. Dragging works too."));
  }
  if (!locked && spec.kind === "order") wrap.append(el("p", "howto", "Put the first action at the top. Use the buttons or drag a row."));
  if (!locked && spec.kind === "terminal") wrap.append(el("p", "howto", "This prompt is simulated. It does not touch a real system. Press Enter to run a command."));
  if (spec.kind === "match") wrap.append(renderMatch(spec, work, locked, onChange));
  if (spec.kind === "order") wrap.append(renderOrder(spec, work, locked, onChange));
  if (spec.kind === "blanks") wrap.append(renderBlanks(spec, work, locked, onChange));
  if (spec.kind === "terminal") wrap.append(renderTerminal(spec, work, locked, onChange));
  if (spec.kind === "network") wrap.append(renderNetwork(spec, work, locked, onChange));
  return wrap;
}
