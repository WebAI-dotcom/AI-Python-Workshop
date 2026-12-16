// پرسش‌های کوتاه برای سه حوزه درسی
const topics = {
  math: { title: "ریاضی", questions: [
    { q: "حاصل ۷ × ۸ چند است؟", a: ["۵۴", "۵۶", "۶۴"], correct: 1 },
    { q: "نصف ۳۶ چند می‌شود؟", a: ["۱۲", "۱۸", "۲۴"], correct: 1 }
  ]},
  science: { title: "علوم", questions: [
    { q: "کدام سیاره به سیاره سرخ معروف است؟", a: ["مریخ", "زهره", "مشتری"], correct: 0 },
    { q: "گیاهان برای فتوسنتز به چه چیزی نیاز دارند؟", a: ["نور", "صدای بلند", "پلاستیک"], correct: 0 }
  ]},
  social: { title: "مطالعات اجتماعی", questions: [
    { q: "نقشه برای چه کاری استفاده می‌شود؟", a: ["نمایش مکان‌ها", "پخت غذا", "اندازه‌گیری دما"], correct: 0 },
    { q: "کدام مورد نمونه‌ای از همکاری اجتماعی است؟", a: ["کار گروهی", "بی‌توجهی", "تخریب"], correct: 0 }
  ]}
};

let topic = "math";
let index = 0;
let score = 0;
let answered = false;

const titleEl = document.querySelector("#topic-title");
const questionEl = document.querySelector("#question");
const answersEl = document.querySelector("#answers");
const feedbackEl = document.querySelector("#feedback");
const scoreEl = document.querySelector("#score");

function renderQuestion() {
  // پرسش و گزینه‌های فعلی را در صفحه نمایش می‌دهیم
  const item = topics[topic].questions[index];
  titleEl.textContent = topics[topic].title;
  questionEl.textContent = item.q;
  answersEl.innerHTML = "";
  feedbackEl.textContent = "";
  answered = false;
  item.a.forEach((answer, i) => {
    const button = document.createElement("button");
    button.textContent = answer;
    button.addEventListener("click", () => checkAnswer(i));
    answersEl.appendChild(button);
  });
}

function checkAnswer(choice) {
  // از ثبت چندباره پاسخ یک پرسش جلوگیری می‌کنیم
  if (answered) return;
  answered = true;
  const correct = topics[topic].questions[index].correct;
  if (choice === correct) {
    score += 1;
    feedbackEl.textContent = "آفرین! پاسخ درست است 🌟";
  } else {
    feedbackEl.textContent = "تلاش خوبی بود؛ پاسخ درست را بررسی کن.";
  }
  scoreEl.textContent = String(score);
}

document.querySelectorAll("[data-topic]").forEach(button => {
  button.addEventListener("click", () => {
    topic = button.dataset.topic;
    index = 0;
    renderQuestion();
  });
});

document.querySelector("#next").addEventListener("click", () => {
  index = (index + 1) % topics[topic].questions.length;
  renderQuestion();
});

renderQuestion();
