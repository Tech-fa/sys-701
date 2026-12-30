import { gradePbq, pbqIncomplete, preparePbq, renderPbq, renderPbqResult } from "./pbq.js?v=5";

const CATALOG_URL = new URL("../versions/catalog.json", import.meta.url);
const DOMAINS = {
  1: "General security concepts",
  2: "Threats and mitigations",
  3: "Security architecture",
  4: "Security operations",
  5: "Security program management",
};

const titleEl = document.querySelector("#title");
const eyebrowEl = document.querySelector("#eyebrow");
const scoreEl = document.querySelector("#score");
const mapEl = document.querySelector("#map");
const mainEl = document.querySelector("#main");
const resetEl = document.querySelector("#reset");
const examSelect = document.querySelector("#exam-select");

let exam = null;
let session = null;

function storageKey() {
  return `${exam.exam_id}:session`;
}

function emptySession() {
  return { examId: exam.exam_id, index: 0, items: {} };
}

function loadSession() {
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey()) || "null");
    if (!saved || saved.examId !== exam.exam_id || !saved.items) return emptySession();
    saved.index = Math.min(Math.max(0, saved.index || 0), exam.questions.length - 1);
    return saved;
  } catch {
    return emptySession();
  }
}

function saveSession() {
  localStorage.setItem(storageKey(), JSON.stringify(session));
}

function itemState(question) {
  if (!session.items[question.id]) {
    session.items[question.id] = { choice: null, text: "", submitted: false, correct: null };
  }
  const state = session.items[question.id];
  if (question.pbq) preparePbq(question, state);
  return state;
}

function tally() {
  const states = Object.values(session.items).filter((item) => item.submitted && item.correct !== null);
  const correct = states.filter((item) => item.correct).length;
  return { answered: states.length, correct };
}

function currentQuestion() {
  return exam.questions[session.index];
}

function renderScore() {
  const { answered, correct } = tally();
  const wrong = answered - correct;
  scoreEl.textContent = answered
    ? `${correct} correct · ${wrong} wrong · ${exam.questions.length - answered} left`
    : `${exam.questions.length} questions`;
}

function renderMap() {
  mapEl.replaceChildren();
  exam.questions.forEach((question, index) => {
    const state = itemState(question);
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = String(question.number);
    if (index === session.index) button.setAttribute("aria-current", "true");
    let status = "unanswered";
    if (state.submitted && state.correct === true) {
      button.classList.add("is-correct");
      status = "correct";
    } else if (state.submitted && state.correct === false) {
      button.classList.add("is-wrong");
      status = "incorrect";
    } else if (state.submitted) {
      button.classList.add("is-pending");
      status = "needs a mark";
    }
    button.setAttribute("aria-label", `Question ${question.number}, ${status}`);
    button.addEventListener("click", () => {
      session.index = index;
      saveSession();
      render();
    });
    mapEl.append(button);
  });
}

function resultBlock(question, state) {
  const box = document.createElement("div");
  box.setAttribute("role", "status");
  if (question.type === "multiple_choice") {
    box.className = `result ${state.correct ? "result-correct" : "result-wrong"}`;
    const heading = document.createElement("h2");
    heading.textContent = state.correct ? "Correct" : "Incorrect";
    const answer = question.choices.find((choice) => choice.id === question.answer);
    const detail = document.createElement("p");
    detail.className = "explain";
    detail.textContent = state.correct
      ? question.explanation
      : `The answer is ${question.answer}. ${answer.text} ${question.explanation}`;
    box.append(heading, detail);
    return box;
  }

  const marked = state.correct !== null;
  box.className = `result ${marked ? (state.correct ? "result-correct" : "result-wrong") : "result-pending"}`;
  const heading = document.createElement("h2");
  heading.textContent = !marked ? "Compare your answer" : state.correct ? "Marked correct" : "Marked incorrect";
  const model = document.createElement("p");
  model.className = "model";
  model.textContent = question.answer.model_answer;
  const points = document.createElement("ul");
  points.className = "points";
  question.answer.required_points.forEach((point) => {
    const li = document.createElement("li");
    li.textContent = point;
    points.append(li);
  });
  const explain = document.createElement("p");
  explain.className = "explain";
  explain.textContent = question.explanation;
  const marks = document.createElement("div");
  marks.className = "marks";
  marks.append(
    markButton("I met the required points", true, state),
    markButton("I missed them", false, state),
  );
  box.append(heading, model, points, explain, marks);
  return box;
}

function markButton(label, correct, state) {
  const button = document.createElement("button");
  button.type = "button";
  button.className = correct ? "mark" : "mark secondary";
  button.textContent = label;
  button.setAttribute("aria-pressed", state.correct === correct ? "true" : "false");
  button.addEventListener("click", () => {
    state.correct = correct;
    saveSession();
    render();
  });
  return button;
}

function renderQuestion() {
  const question = currentQuestion();
  const state = itemState(question);
  const card = document.createElement("article");
  card.className = "card";

  const meta = document.createElement("p");
  meta.className = "meta";
  meta.textContent = `Question ${question.number} of ${exam.questions.length} · Domain ${question.domain}: ${DOMAINS[question.domain]} · ${question.objective} ${question.topic}`;

  const stem = document.createElement("p");
  stem.className = "stem";
  stem.textContent = question.stem;
  card.append(meta, stem);

  if (question.type === "multiple_choice") {
    const fieldset = document.createElement("fieldset");
    fieldset.className = "choices";
    const legend = document.createElement("legend");
    legend.className = "task";
    legend.textContent = "Choose one answer.";
    fieldset.append(legend);
    question.choices.forEach((choice) => {
      const label = document.createElement("label");
      label.className = "choice";
      if (state.submitted && choice.id === question.answer) label.classList.add("is-correct");
      if (state.submitted && state.choice === choice.id && choice.id !== question.answer) label.classList.add("is-wrong");
      const input = document.createElement("input");
      input.type = "radio";
      input.name = "choice";
      input.value = choice.id;
      input.checked = state.choice === choice.id;
      input.disabled = state.submitted;
      input.addEventListener("change", () => {
        state.choice = choice.id;
        saveSession();
      });
      const letter = document.createElement("span");
      letter.className = "letter";
      letter.textContent = choice.id;
      const text = document.createElement("span");
      text.textContent = choice.text;
      label.append(input, letter, text);
      fieldset.append(label);
    });
    card.append(fieldset);
  } else if (question.pbq) {
    card.classList.add("pbq-card");
    card.append(renderPbq(question, state, (options = {}) => {
      saveSession();
      if (!options.saveOnly) render();
    }));
  } else {
    const task = document.createElement("p");
    task.className = "task";
    task.textContent = question.task;
    const input = document.createElement("textarea");
    input.value = state.text;
    input.disabled = state.submitted;
    input.setAttribute("aria-label", "Your answer");
    input.addEventListener("input", () => {
      state.text = input.value;
      saveSession();
    });
    card.append(task, input);
  }

  const hint = document.createElement("p");
  hint.className = "hint";
  hint.hidden = true;

  const actions = document.createElement("div");
  actions.className = "actions";
  const submit = document.createElement("button");
  submit.type = "button";
  submit.className = "submit";
  submit.textContent = "Submit";
  submit.hidden = state.submitted;
  submit.addEventListener("click", () => {
    if (question.type === "multiple_choice" && !state.choice) {
      hint.hidden = false;
      hint.textContent = "Choose an answer before submitting.";
      return;
    }
    if (question.pbq) {
      const message = pbqIncomplete(question, state);
      if (message) {
        hint.hidden = false;
        hint.textContent = message;
        return;
      }
    } else if (question.type === "project" && !state.text.trim()) {
      hint.hidden = false;
      hint.textContent = "Write an answer before submitting.";
      return;
    }
    state.submitted = true;
    if (question.type === "multiple_choice") state.correct = state.choice === question.answer;
    if (question.pbq) state.correct = gradePbq(question, state);
    saveSession();
    render();
  });
  actions.append(submit);
  card.append(hint, actions);
  if (state.submitted) card.append(question.pbq ? renderPbqResult(question, state) : resultBlock(question, state));

  const pager = document.createElement("div");
  pager.className = "pager";
  pager.append(
    pagerButton("Previous", session.index === 0, -1),
    pagerButton("Next", session.index === exam.questions.length - 1, 1),
  );
  const nextExam = catalog.exams.find((entry) => entry.version === exam.version + 1);
  if (nextExam && session.index === exam.questions.length - 1) {
    const button = document.createElement("a");
    button.className = "nav-button";
    button.href = `?v=${nextExam.version}`;
    button.textContent = `Next: ${examLabel(nextExam)}`;
    pager.append(button);
  }
  mainEl.replaceChildren(card, pager);
}

function pagerButton(label, disabled, delta) {
  const button = document.createElement("button");
  button.type = "button";
  button.className = "nav-button";
  button.textContent = label;
  button.disabled = disabled;
  button.addEventListener("click", () => {
    session.index += delta;
    saveSession();
    render();
  });
  return button;
}

function examLabel(entry) {
  return entry.version === 1 ? "Exam 1 · warmup" : `Hard exam ${entry.version - 1}`;
}

function savedProgress(examId) {
  try {
    const saved = JSON.parse(localStorage.getItem(`${examId}:session`) || "null");
    if (!saved || !saved.items) return { answered: 0, correct: 0 };
    const states = Object.values(saved.items).filter((item) => item.submitted && item.correct !== null);
    return { answered: states.length, correct: states.filter((item) => item.correct).length };
  } catch {
    return { answered: 0, correct: 0 };
  }
}

function fillExamSelect(catalog, current) {
  examSelect.replaceChildren();
  const stay = document.createElement("option");
  stay.value = "";
  stay.textContent = "All exams";
  examSelect.append(stay);
  catalog.exams.forEach((entry) => {
    const option = document.createElement("option");
    option.value = String(entry.version);
    const progress = savedProgress(entry.id);
    option.textContent = progress.answered
      ? `${examLabel(entry)} · ${progress.correct}/${progress.answered}`
      : examLabel(entry);
    examSelect.append(option);
  });
  examSelect.value = current ? String(current) : "";
}

function openVersion(version) {
  const url = new URL(location.href);
  if (version) url.searchParams.set("v", version);
  else url.searchParams.delete("v");
  location.assign(url);
}

const TUTOR_URL = "http://127.0.0.1:8878";
const tutorEl = document.querySelector("#tutor");
const tutorLogEl = document.querySelector("#tutor-log");
const tutorForm = document.querySelector("#tutor-form");
const tutorInput = document.querySelector("#tutor-input");
const tutorStatusEl = document.querySelector("#tutor-status");
const workspaceEl = document.querySelector(".workspace");
let tutorScope = "question";
let tutorKey = "";
let tutorRequest = 0;

function tutorStorageKey(key) {
  return `tutor-log:${key}`;
}

function loadTutorLog(key) {
  try {
    const saved = JSON.parse(sessionStorage.getItem(tutorStorageKey(key)) || "[]");
    return Array.isArray(saved) ? saved : [];
  } catch {
    return [];
  }
}

function saveTutorLog(key, entries) {
  sessionStorage.setItem(tutorStorageKey(key), JSON.stringify(entries));
}

function renderTutorLog(entries) {
  tutorLogEl.replaceChildren();
  entries.forEach((entry) => {
    const line = document.createElement("p");
    line.className = "tutor-line";
    const who = document.createElement("span");
    who.className = "who";
    who.textContent = entry.role === "you" ? "you › " : "agent › ";
    line.append(who, document.createTextNode(entry.text));
    tutorLogEl.append(line);
  });
  tutorLogEl.scrollTop = tutorLogEl.scrollHeight;
}

function setTutorStatus(text) {
  tutorStatusEl.textContent = text;
}

function questionContext(question) {
  const context = {
    number: question.number,
    domain: question.domain,
    objective: question.objective,
    topic: question.topic,
    stem: question.stem,
    type: question.type,
  };
  if (question.choices) context.choices = question.choices;
  if (question.task) context.task = question.task;
  if (question.pbq) {
    context.performance = {
      kind: question.pbq.kind,
      instruction: question.pbq.instruction,
      bins: question.pbq.bins,
      items: question.pbq.items,
      steps: question.pbq.steps,
      blanks: question.pbq.blanks,
      zones: question.pbq.zones,
      nodes: question.pbq.nodes,
      rules: question.pbq.rules,
    };
  }
  if (question.answer) context.answer = question.answer;
  if (question.explanation) context.explanation = question.explanation;
  return context;
}

function tutorContext() {
  if (tutorScope === "exam") {
    return {
      examId: exam.exam_id,
      title: exam.title,
      questions: exam.questions.map(questionContext),
    };
  }
  return {
    examId: exam.exam_id,
    title: exam.title,
    question: questionContext(currentQuestion()),
  };
}

function currentTutorKey() {
  if (tutorScope === "exam") return `${exam.exam_id}:exam`;
  return `${exam.exam_id}:q:${currentQuestion().id}`;
}

async function tutorPost(path, payload) {
  const response = await fetch(`${TUTOR_URL}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok || data.ok === false) {
    throw new Error(data.error || "The agent session did not answer.");
  }
  return data;
}

async function ensureTutor(key) {
  const request = ++tutorRequest;
  setTutorStatus("Loading this into the agent…");
  tutorInput.disabled = true;
  try {
    await tutorPost("/session", { key, scope: tutorScope, context: tutorContext() });
    if (request !== tutorRequest || key !== tutorKey) return;
    setTutorStatus("Cursor agent · ask mode");
  } catch (error) {
    if (request !== tutorRequest) return;
    setTutorStatus(error.message.includes("fetch")
      ? "Start the agent session with: python3 tutor_server.py"
      : error.message);
  } finally {
    if (request === tutorRequest) tutorInput.disabled = false;
  }
}

function syncTutor() {
  if (!exam) return;
  tutorEl.hidden = false;
  document.body.classList.add("is-asking");
  workspaceEl.classList.add("has-tutor");
  const key = currentTutorKey();
  if (key === tutorKey) return;
  tutorKey = key;
  renderTutorLog(loadTutorLog(key));
  tutorInput.placeholder = tutorScope === "exam" ? "Ask about this exam" : "Ask about this question";
  ensureTutor(key);
}

function hideTutor() {
  tutorEl.hidden = true;
  document.body.classList.remove("is-asking");
  workspaceEl.classList.remove("has-tutor");
  tutorKey = "";
}

tutorEl.querySelectorAll("[data-scope]").forEach((button) => {
  button.addEventListener("click", () => {
    tutorScope = button.dataset.scope;
    tutorEl.querySelectorAll("[data-scope]").forEach((item) => {
      item.setAttribute("aria-pressed", item === button ? "true" : "false");
    });
    tutorKey = "";
    if (exam) syncTutor();
  });
});

tutorForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const text = tutorInput.value.trim();
  if (!text || !tutorKey || tutorInput.disabled) return;
  const key = tutorKey;
  const entries = loadTutorLog(key);
  entries.push({ role: "you", text });
  saveTutorLog(key, entries);
  renderTutorLog(entries);
  tutorInput.value = "";
  tutorInput.disabled = true;
  setTutorStatus("Asking…");
  try {
    const data = await tutorPost("/ask", { key, text });
    if (key !== tutorKey) return;
    const next = loadTutorLog(key);
    next.push({ role: "agent", text: data.reply || "" });
    saveTutorLog(key, next);
    renderTutorLog(next);
    setTutorStatus("Cursor agent · ask mode");
  } catch (error) {
    if (key === tutorKey) setTutorStatus(error.message);
  } finally {
    if (key === tutorKey) tutorInput.disabled = false;
  }
});

const STUDY_SET = [
  { mode: "practice", file: "practice-exam.html", title: "Full practice exam", detail: "784 questions · every option explained" },
  { mode: "mock", file: "90-minute-exam.html", title: "90-minute exam", detail: "85 questions · timed · take it after the practice exam" },
];

function studyProgress(mode) {
  try {
    const saved = JSON.parse(localStorage.getItem(`secplus-study:${mode}`) || "null") || {};
    if (mode === "practice") {
      const done = Object.values(saved.a || {}).filter((item) => item.done).length;
      return done ? ` · ${done} answered` : "";
    }
    if (saved.start && !saved.end) return " · in progress";
    const tries = (saved.history || []).length;
    return tries ? ` · best score ${Math.round(100 + 800 * Math.max(...saved.history.map((item) => item.p)))}` : "";
  } catch {
    return "";
  }
}

function studySetList() {
  const list = document.createElement("ul");
  list.className = "exam-list";
  STUDY_SET.forEach((entry) => {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = new URL(`../study-set/${entry.file}`, import.meta.url).href;
    const name = document.createElement("span");
    const title = document.createElement("strong");
    title.textContent = entry.title;
    const meta = document.createElement("span");
    meta.className = "meta";
    meta.textContent = entry.detail + studyProgress(entry.mode);
    name.append(title, meta);
    link.append(name);
    item.append(link);
    list.append(item);
  });
  return list;
}

function renderChooser(catalog) {
  titleEl.textContent = "Security+ practice exams";
  eyebrowEl.textContent = "Saved in this browser";
  scoreEl.textContent = "";
  mapEl.replaceChildren();
  resetEl.hidden = true;
  mainEl.classList.remove("is-pbq");
  hideTutor();
  const section = document.createElement("section");
  section.className = "chooser";
  const lead = document.createElement("p");
  lead.textContent = "Older exams. Take them in order. Exam 1 is the warmup. Hard exams 1 through 10 are new questions, and none of the eleven exams repeat a question.";
  const list = document.createElement("ol");
  list.className = "exam-list";
  catalog.exams.forEach((entry) => {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = `?v=${entry.version}`;
    const name = document.createElement("span");
    const title = document.createElement("strong");
    title.textContent = examLabel(entry);
    const meta = document.createElement("span");
    meta.className = "meta";
    const progress = savedProgress(entry.id);
    meta.textContent = progress.answered
      ? `${progress.correct} correct of ${progress.answered} answered · 90 questions`
      : "90 questions · not started";
    name.append(title, meta);
    link.append(name);
    item.append(link);
    list.append(item);
  });
  const start = document.createElement("p");
  start.textContent = "Start here. The practice exam covers the whole course, and the 90-minute exam tests you on it.";
  section.append(start, studySetList(), lead, list);
  mainEl.replaceChildren(section);
}

function render() {
  mainEl.classList.toggle("is-pbq", Boolean(currentQuestion().pbq));
  titleEl.textContent = exam.title;
  eyebrowEl.textContent = `${examLabel(catalogEntry)} · saved in this browser`;
  renderScore();
  renderMap();
  renderQuestion();
  syncTutor();
}

function showError(message) {
  titleEl.textContent = "Exam could not load";
  mainEl.replaceChildren();
  const p = document.createElement("p");
  p.className = "status";
  p.textContent = message;
  mainEl.append(p);
}

resetEl.addEventListener("click", () => {
  if (!exam) return;
  const sure = window.confirm("Clear every answer in this browser and start at question 1?");
  if (!sure) return;
  session = emptySession();
  saveSession();
  render();
});

let catalog = { exams: [] };
let catalogEntry = null;

examSelect.addEventListener("change", () => openVersion(examSelect.value));

const catalogResponse = await fetch(CATALOG_URL);
if (!catalogResponse.ok) {
  showError("The exam list did not load. From the youtube-course folder, run: python3 -m http.server 8877 --bind 127.0.0.1");
} else {
  catalog = await catalogResponse.json();
  const requested = new URLSearchParams(location.search).get("v");
  if (!requested) {
    fillExamSelect(catalog, "");
    renderChooser(catalog);
  } else {
    catalogEntry = catalog.exams.find((entry) => String(entry.version) === requested);
    if (!catalogEntry) {
      showError("That exam is not in the list.");
    } else {
      const response = await fetch(new URL(`../${catalogEntry.file}?v=7`, import.meta.url));
      if (!response.ok) {
        showError("That exam file did not load.");
      } else {
        exam = await response.json();
        session = loadSession();
        resetEl.hidden = false;
        fillExamSelect(catalog, exam.version);
        render();
      }
    }
  }
}
