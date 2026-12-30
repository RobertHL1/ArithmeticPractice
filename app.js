'use strict';

function randomInt(min, max) {
  return min + Math.floor(Math.random() * (max - min + 1));
}

function binaryQuestion(a, operator, b, answer) {
  return { text: `${a} ${operator} ${b}`, answer };
}

function addition(min, max) {
  const a = randomInt(min, max);
  const b = randomInt(min, max);
  return binaryQuestion(a, '+', b, a + b);
}

function subtraction(min, max) {
  const a = randomInt(min, max);
  const b = randomInt(min, max);
  return binaryQuestion(a, '−', b, a - b);
}

function subtractionWithBorrowing() {
  const units = randomInt(0, 8);
  const a = randomInt(1, 9) * 10 + units;
  const b = randomInt(units + 1, 9);
  return binaryQuestion(a, '−', b, a - b);
}

function parseFactors(text) {
  const numbers = new Set();
  for (const part of text.split(',')) {
    const match = part.trim().match(/^(\d{1,2})(?:\s*[-–]\s*(\d{1,2}))?$/);
    if (!match) return null;
    const start = Number(match[1]);
    const end = Number(match[2] ?? match[1]);
    if (start < 1 || end < start) return null;
    for (let n = start; n <= end; n++) numbers.add(n);
  }
  return [...numbers];
}

function formatFactors(numbers) {
  const sorted = [...numbers].sort((a, b) => a - b);
  const parts = [];
  for (let i = 0; i < sorted.length; i++) {
    const start = sorted[i];
    while (sorted[i + 1] === sorted[i] + 1) i++;
    parts.push(start === sorted[i] ? start : `${start}-${sorted[i]}`);
  }
  return parts.join(', ');
}

function timesTables() {
  const [tables, multipliers] = session.factors;
  const a = tables[randomInt(0, tables.length - 1)];
  const b = multipliers[randomInt(0, multipliers.length - 1)];
  return binaryQuestion(a, '×', b, a * b);
}

function basicDivision() {
  const quotient = randomInt(1, 10);
  const divisor = randomInt(1, 10);
  return binaryQuestion(divisor * quotient, '÷', divisor, quotient);
}

const fiveEndingSquares = Array.from({ length: 9 }, (_, i) => {
  const base = 15 + i * 10;
  return { text: `${base}²`, answer: base ** 2 };
});

function squareEndingInFive(recent) {
  const available = fiveEndingSquares.filter((question) => !recent.includes(question.text));
  return available[randomInt(0, available.length - 1)];
}

function multiplyByEleven() {
  const n = randomInt(10, 99);
  return binaryQuestion(n, '×', 11, n * 11);
}

function complementMultiplication() {
  const tens = randomInt(1, 9) * 10;
  const units = randomInt(1, 9);
  const a = tens + units;
  const b = tens + 10 - units;
  return binaryQuestion(a, '×', b, a * b);
}

const exercises = {
  beginnerAddition: { label: 'Beginner Addition', generate: () => addition(10, 99) },
  borrowing: { label: 'Basic Subtraction With Borrowing', generate: subtractionWithBorrowing },
  beginnerSubtraction: { label: 'Beginner Subtraction', generate: () => subtraction(10, 99), signed: true },
  timesTables: { label: 'Times Tables', generate: timesTables },
  basicDivision: { label: 'Basic Division', generate: basicDivision },
  squareWithFive: { label: 'Squares Ending in 5', generate: squareEndingInFive },
  multiplyByEleven: { label: 'Multiplication by 11', generate: multiplyByEleven },
  complementMultiplication: { label: 'Complement Multiplication', generate: complementMultiplication },
};

const byId = (id) => document.getElementById(id);
const screens = ['setup', 'game', 'results'].map(byId);
const game = byId('game');
const mode = byId('mode');
const duration = byId('duration');
const customDuration = byId('custom-duration');
const customSeconds = byId('custom-seconds');
const filters = byId('random-filters');
const tableOptions = byId('table-options');
const factorFields = [byId('tables'), byId('multipliers')];
const exerciseList = byId('exercise-list');
const setupError = byId('setup-error');
const answerInput = byId('answer');
const timer = byId('timer');
const feedback = byId('feedback');
const expiryMessage = byId('expiry-message');
const toggleSign = byId('toggle-sign');
const randomMode = 'random';
const recentQuestions = [];
const checks = new Map();
let session = null;
let timerId = null;

const exerciseChoices = byId('exercise-choices');
for (const [id, text] of [[randomMode, 'Random'], ...Object.entries(exercises).map(
  ([id, exercise]) => [id, exercise.label],
)]) {
  const choice = document.createElement('label');
  choice.className = 'choice';
  const radio = document.createElement('input');
  radio.type = 'radio';
  radio.name = 'mode';
  radio.value = id;
  radio.checked = id === randomMode;
  const caption = document.createElement('span');
  caption.textContent = text;
  choice.append(radio, caption);
  exerciseChoices.append(choice);
}

for (const [id, exercise] of Object.entries(exercises)) {
  const label = document.createElement('label');
  const check = document.createElement('input');
  check.type = 'checkbox';
  check.checked = true;
  label.className = 'exercise-option';
  label.append(check, exercise.label);
  exerciseList.append(label);
  checks.set(id, check);
}

function initFactorPicker() {
  const dialog = byId('picker');
  const grid = byId('number-grid');
  const range = byId('pick-range');
  const apply = byId('apply-picks');
  let field;
  let picks;
  let choosingRange = false;
  let first = null;

  function render() {
    range.setAttribute('aria-pressed', choosingRange);
    byId('picker-help').textContent = !choosingRange ? 'Click numbers to add or remove them.'
      : first === null ? 'Click the first number of the new range.' : 'Click the last number.';
    for (const button of grid.children) {
      button.setAttribute('aria-pressed', picks.has(Number(button.textContent)));
    }
    byId('pick-count').textContent = `${picks.size} selected`;
    apply.disabled = !picks.size || choosingRange;
  }

  function replace(values) {
    picks = new Set(values);
    choosingRange = false;
    first = null;
    render();
  }

  for (let n = 1; n <= 99; n++) {
    const button = document.createElement('button');
    button.className = 'secondary';
    button.textContent = n;
    button.addEventListener('click', () => {
      if (!choosingRange) {
        if (!picks.delete(n)) picks.add(n);
      } else if (first === null) {
        first = n;
        picks = new Set([n]);
      } else {
        for (let i = Math.min(first, n); i <= Math.max(first, n); i++) picks.add(i);
        choosingRange = false;
        first = null;
      }
      render();
    });
    grid.append(button);
  }

  for (const input of factorFields) {
    const opener = byId(`pick-${input.id}`);
    opener.addEventListener('click', () => {
      field = input;
      byId('picker-title').textContent = opener.textContent;
      replace(parseFactors(field.value) ?? []);
      dialog.showModal();
      grid.scrollTop = 0;
    });
  }
  range.addEventListener('click', () => {
    choosingRange = !choosingRange;
    first = null;
    render();
  });
  byId('first-ten').addEventListener('click', () => replace(parseFactors('1-10')));
  byId('first-twelve').addEventListener('click', () => replace(parseFactors('1-12')));
  byId('clear-picks').addEventListener('click', () => replace([]));
  byId('cancel-picks').addEventListener('click', () => dialog.close());
  apply.addEventListener('click', () => {
    field.value = formatFactors(picks);
    clearSetupError();
    dialog.close();
  });
}

initFactorPicker();

function showScreen(id) {
  for (const screen of screens) {
    screen.hidden = screen.id !== id;
  }
}

function clearSetupError() {
  setupError.hidden = true;
  setupError.textContent = '';
  customSeconds.removeAttribute('aria-invalid');
  for (const field of factorFields) field.removeAttribute('aria-invalid');
}

function updateSetup() {
  const selected = mode.querySelector('input:checked').value;
  filters.hidden = selected !== randomMode;
  tableOptions.hidden = selected !== 'timesTables'
    && !(selected === randomMode && checks.get('timesTables').checked);
  clearSetupError();
}

function setupProblem(message, field) {
  setupError.textContent = message;
  setupError.hidden = false;
  field.focus();
}

function cancelTimer() {
  window.clearInterval(timerId);
  timerId = null;
}

function startSession() {
  clearSetupError();
  const exercise = mode.querySelector('input:checked').value;
  const pool = exercise === randomMode
    ? Array.from(checks.keys()).filter((id) => checks.get(id).checked)
    : [exercise];

  if (pool.length === 0) {
    setupProblem('Select at least one exercise for random mode.', checks.values().next().value);
    return;
  }

  const factors = [];
  if (pool.includes('timesTables')) {
    for (const field of factorFields) {
      const values = parseFactors(field.value);
      if (!values) {
        field.setAttribute('aria-invalid', 'true');
        setupProblem('Enter numbers from 1 to 99 or ascending ranges, separated by commas.', field);
        return;
      }
      factors.push(values);
    }
  }

  const durationValue = duration.querySelector('input:checked').value;
  let seconds = Number(durationValue);
  if (durationValue === 'custom') {
    seconds = customSeconds.valueAsNumber;
    if (!Number.isInteger(seconds) || seconds < 5 || seconds > 3600) {
      customSeconds.setAttribute('aria-invalid', 'true');
      setupProblem('Enter a whole number from 5 to 3,600 seconds.', customSeconds);
      return;
    }
  }

  cancelTimer();
  session = {
    pool,
    factors,
    question: null,
    correct: 0,
    incorrect: 0,
    started: performance.now(),
    durationMs: seconds * 1000,
    expired: false,
    correctAtExpiry: 0,
  };
  game.classList.remove('expired');
  expiryMessage.hidden = true;
  byId('score').textContent = '0';
  byId('timer-label').textContent = seconds ? 'Time left' : 'Elapsed time';
  setFeedback('');
  showScreen('game');
  nextQuestion();
  updateTimer();
  timerId = window.setInterval(updateTimer, 100);
}

function nextQuestion() {
  const exercise = exercises[session.pool[randomInt(0, session.pool.length - 1)]];
  let question = exercise.generate(recentQuestions);
  for (let attempt = 0; attempt < 30 && recentQuestions.includes(question.text); attempt++) {
    question = exercise.generate(recentQuestions);
  }
  recentQuestions.push(question.text);
  // Squares ending in 5 have nine possible questions. Leave at least one available.
  if (recentQuestions.length > 8) {
    recentQuestions.shift();
  }

  session.question = question;
  byId('category').textContent = exercise.label;
  byId('question').textContent = question.text;
  toggleSign.hidden = !exercise.signed;
  answerInput.value = '';
  answerInput.focus();
}

function formatTime(seconds) {
  const minutes = Math.floor(seconds / 60);
  return `${minutes}:${String(seconds % 60).padStart(2, '0')}`;
}

function updateTimer(now = performance.now()) {
  if (!session || session.expired) return;

  const elapsed = now - session.started;
  if (session.durationMs === 0) {
    timer.textContent = formatTime(Math.floor(elapsed / 1000));
    return;
  }

  const remaining = Math.max(0, session.durationMs - elapsed);
  timer.textContent = formatTime(Math.ceil(remaining / 1000));
  if (remaining === 0) {
    session.expired = true;
    session.correctAtExpiry = session.correct;
    cancelTimer();
    game.classList.add('expired');
    expiryMessage.hidden = false;
    setFeedback('');
  }
}

function setFeedback(message, isError = false) {
  feedback.textContent = message;
  feedback.classList.toggle('error', isError);
}

function parseAnswer(text) {
  const normalized = text.trim().replace(/^−/, '-');
  return /^[+-]?[0-9]+$/.test(normalized) ? Number(normalized) : null;
}

function recordAnswer(correct) {
  if (correct) {
    session.correct += 1;
    byId('score').textContent = String(session.correct);
  } else {
    session.incorrect += 1;
  }

  const correction = correct ? '' : `${session.question.text} = ${session.question.answer}`;
  if (session.expired) {
    finishSession(correction);
    return;
  }

  setFeedback(correct ? 'Correct!' : correction, !correct);
  nextQuestion();
}

function submitAnswer(automatic = false) {
  if (!session) return;
  updateTimer();

  const text = answerInput.value.trim();
  const value = parseAnswer(text);
  if (value === session.question.answer) {
    recordAnswer(true);
  } else if (automatic) {
    return;
  } else if (session.expired || value !== null) {
    recordAnswer(false);
  } else if (text !== '') {
    setFeedback('Enter a whole number.', true);
    answerInput.focus();
  }
}

function finishSession(correction = '') {
  if (!session) return;
  const now = performance.now();
  updateTimer(now);
  cancelTimer();

  const { correct, incorrect, expired, durationMs, correctAtExpiry, started } = session;
  const total = correct + incorrect;
  const paceCount = expired ? correctAtExpiry : correct;
  const paceMinutes = Math.max(expired ? durationMs : now - started, 1000) / 60000;

  byId('results-heading').textContent = expired ? 'Time’s up!' : 'Session ended';
  byId('result-correct').textContent = String(correct);
  byId('result-incorrect').textContent = String(incorrect);
  byId('result-accuracy').textContent = total ? `${Math.round(100 * correct / total)}%` : '0%';
  byId('result-pace-label').textContent = expired ? 'Correct per minute (timed)' : 'Correct per minute';
  byId('result-pace').textContent = (paceCount / paceMinutes).toFixed(1);
  byId('final-correction').textContent = correction;
  byId('final-correction').hidden = !correction;

  session = null;
  showScreen('results');
  byId('results-heading').focus();
}

function showSetup() {
  cancelTimer();
  session = null;
  updateSetup();
  showScreen('setup');
  mode.querySelector('input:checked').focus();
}

function setAllChecks(checked) {
  for (const check of checks.values()) {
    check.checked = checked;
  }
  updateSetup();
}

mode.addEventListener('change', updateSetup);
duration.addEventListener('change', updateSetup);
customSeconds.addEventListener('input', () => {
  customDuration.checked = true;
  clearSetupError();
});
exerciseList.addEventListener('change', updateSetup);
tableOptions.addEventListener('input', clearSetupError);
updateSetup();
byId('select-all').addEventListener('click', () => setAllChecks(true));
byId('select-none').addEventListener('click', () => setAllChecks(false));
byId('setup-form').addEventListener('submit', (event) => {
  event.preventDefault();
  startSession();
});

answerInput.addEventListener('input', (event) => {
  if (!event.isComposing) submitAnswer(true);
});
answerInput.addEventListener('compositionend', () => submitAnswer(true));
byId('answer-form').addEventListener('submit', (event) => {
  event.preventDefault();
  submitAnswer();
});
toggleSign.addEventListener('click', () => {
  const text = answerInput.value.trim();
  answerInput.value = /^[-−]/.test(text) ? text.slice(1) : '-' + text.replace(/^\+/, '');
  answerInput.focus();
  submitAnswer(true);
});
byId('skip').addEventListener('click', () => {
  if (!session) return;
  updateTimer();
  recordAnswer(false);
});
byId('end-session').addEventListener('click', () => finishSession());
byId('menu').addEventListener('click', showSetup);
byId('results-menu').addEventListener('click', showSetup);
byId('play-again').addEventListener('click', startSession);
document.addEventListener('keydown', (event) => {
  if (event.defaultPrevented || event.isComposing || event.repeat
      || event.altKey || event.ctrlKey || event.metaKey) {
    return;
  }

  const shortcuts = session
    ? { escape: showSetup, m: showSetup, e: finishSession }
    : { m: showSetup, p: startSession };
  const key = event.key.toLowerCase();
  if ((!session && byId('results').hidden) || !Object.hasOwn(shortcuts, key)) return;

  event.preventDefault();
  shortcuts[key]();
});
