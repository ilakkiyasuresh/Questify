// === Questify Frontend ===

const API_URL = "http://127.0.0.1:5000/api";
const questionBox = document.getElementById("questions");
const coinsDisplay = document.getElementById("coins");
const buildingsContainer = document.getElementById("buildings");
let coins = 0;
let currentQuestionIndex = 0;
let questions = [];

// Fetch all questions from backend
async function loadQuestions() {
  try {
    const response = await fetch(`${API_URL}/questions`);
    if (!response.ok) throw new Error("Backend not responding");
    questions = await response.json();
    showQuestion();
  } catch (err) {
    questionBox.innerHTML = `<p class="text-danger">⚠️ Error loading questions: ${err.message}</p>`;
  }
}

// Display a question
function showQuestion() {
  if (currentQuestionIndex >= questions.length) {
    questionBox.innerHTML = `<h4>🎉 You've completed all questions!</h4>`;
    return;
  }

  const q = questions[currentQuestionIndex];
  questionBox.innerHTML = `
    <h3>${q.question}</h3>
    ${q.options.map(
      (opt) =>
        `<button class="btn btn-outline-light m-2" onclick="submitAnswer(${q.id}, '${opt}')">${opt}</button>`
    ).join("")}
    <div class="mt-3" id="feedback"></div>
  `;
}

// Submit answer to backend
async function submitAnswer(id, selected) {
  const res = await fetch(`${API_URL}/answer`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id, selected })
  });

  const data = await res.json();
  coins = data.coins;
  coinsDisplay.innerText = coins;

  const feedback = document.getElementById("feedback");
  feedback.innerHTML = data.correct
    ? `<p class='text-success fw-bold'>✅ Correct! +${questions[currentQuestionIndex].coins} coins</p>`
    : `<p class='text-danger fw-bold'>❌ Wrong!</p>`;

  setTimeout(() => {
    currentQuestionIndex++;
    showQuestion();
  }, 1000);
}

// Build something
async function build(name, cost) {
  const res = await fetch(`${API_URL}/build`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, cost })
  });

  const data = await res.json();
  coins = data.coins;
  coinsDisplay.innerText = coins;

  if (data.success) {
    const div = document.createElement("div");
    div.className = "mt-3";
    div.innerHTML = `🏗️ You built a <strong>${name}</strong>!`;
    buildingsContainer.appendChild(div);
  } else {
    alert("Not enough coins!");
  }
}

// Initialize
loadQuestions();