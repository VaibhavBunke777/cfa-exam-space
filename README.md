# CFA® Level I (2026) Mock Exam Simulator

A full-fidelity, Computer-Based Testing (CBT) Mock Exam Simulator built for candidates preparing for the **2026 CFA® Level I Examination**. Designed strictly following official CFA Institute format, topic weightings, time allocations, scoring algorithms, and financial calculation requirements.

---

## 🌟 Key Features

### 1. Authentic Examination Structure & Blueprint
- **180 Multiple-Choice Questions (MCQs)**: Exactly three answer choices ($A, B, C$) per question.
- **Two Distinct Sessions**:
  - **Session 1 (90 Questions • 135 Minutes)**:
    - *Ethical and Professional Standards* (22 Qs • 10–15%)
    - *Quantitative Methods* (22 Qs • 11–14%)
    - *Economics* (14 Qs • 6–9%)
    - *Financial Statement Analysis* (22 Qs • 11–14%)
    - *Corporate Finance* (10 Qs • 6–9%)
  - **Session 2 (90 Questions • 135 Minutes)**:
    - *Equities* (22 Qs • 11–14%)
    - *Fixed Income* (22 Qs • 11–14%)
    - *Derivatives and Risk Management* (14 Qs • 6–9%)
    - *Alternative Investments* (14 Qs • 6–9%)
    - *Portfolio Construction* (18 Qs • 8–12%)
- **Target Pace**: Exactly ~90 seconds per question with total test time of 270 minutes (4.5 hours).
- **Equal Weight & Zero Negative Marking**: Unanswered or incorrect questions receive zero penalty.

### 2. Prometric-Style CBT Exam Shell
- **Authoritative Countdown Timer**: 135:00 countdown per session surviving page reloads; auto-submits on `00:00:00`; warning color states at $\le 30$m (Amber) and $\le 5$m (Critical Red).
- **CBT Question Navigator**: 1..90 grid with instant visual indicators for Answered, Unanswered, Marked for Review, and Current Question.
- **Mark for Review Flagging**: Quickly toggle and filter questions marked for follow-up review.
- **Full Keyboard Navigation**:
  - $A, B, C$: Select answer choices
  - $\leftarrow / \rightarrow$: Navigate Previous / Next question
  - $M$: Toggle Mark for Review
  - $Esc$: Close calculator or active dialog
- **Optional Break Period**: Configurable 0, 10, 20, or 30-minute countdown break between Session 1 and Session 2.

### 3. Integrated Texas Instruments BA II Plus Financial Calculator
- Draggable / movable on-screen financial calculator overlay.
- **TVM Engine**: Solves $N, I/Y, PV, PMT, FV$ using exact algebraic solvers and Newton-Raphson iteration.
- **Cash Flow Mode**: Computes Net Present Value ($NPV$) and Internal Rate of Return ($IRR$) for uneven cash flow streams and frequencies.
- **Modes**: End-of-period ($END$) and Beginning-of-period ($BGN$) annuity modes.
- **Scientific / Math Functions**: $\sqrt{x}, x^2, 1/x, y^x, \ln(x), e^x, +/-, \%, M+, MR, MC$.

### 4. Comprehensive Performance Evaluation & Diagnostics
- **Score Analytics**: Overall Score %, Correct count ($X / 180$), and Session 1 vs Session 2 breakdown.
- **Performance Classifications**:
  - $\ge 80\%$: *Excellent*
  - $70\% - 79\%$: *Strong*
  - $60\% - 69\%$: *Developing*
  - $< 60\%$: *Needs Improvement*
- **Weakness Analysis**: Priority Top 3 weakest topics to review with targeted study recommendations.
- **Time Management Analytics**: Average time per question, pace distribution ($<45$s rush vs $>100$s deliberate), and fastest/slowest questions.
- **Longitudinal Trend Tracking**: Score progression over time (Mock 1 $\to$ Mock 4) stored in resilient local persistence.
- **Printable PDF Diagnostic Report**: Dedicated print layout for offline study review.

### 5. Pedagogical Question Bank & Administration
- **180 Authentic Seed Questions**: Complete with KaTeX formulas, financial data tables, SVG yield curves, and distractor rationales explaining why incorrect choices are wrong.
- **Question Bank Manager**: Add custom questions, edit existing items, duplicate, delete, and import/export via structured JSON.

---

## 🚀 Getting Started

### Prerequisites
- Node.js (v18 or newer)
- npm / yarn / pnpm

### Installation
```bash
# Clone or navigate to the project directory
cd "CFA Exam Space"

# Install dependencies
npm install

# Run Vitest unit tests (TVM Math Engine & Randomization tests)
npm run test

# Start local development server
npm run dev

# Build production bundle
npm run build
```

---

## 📐 Project Structure

```
├── src/
│   ├── components/
│   │   ├── admin/             # Question Bank CRUD & JSON Import/Export
│   │   ├── analytics/         # Results Dashboard, Question Review, History View
│   │   ├── calculator/        # BA II Plus Financial Calculator Component
│   │   ├── common/            # MathRenderer (KaTeX), DataTable, FinancialChart
│   │   ├── exam/              # ExamHeader, QuestionPanel, Navigator, BreakScreen, Landing, Instructions, Tutorial
│   │   └── modals/            # Submit Confirmation Modal
│   ├── data/
│   │   └── seedQuestions.ts   # 180 Authentic CFA Level I Questions across 10 Topics
│   ├── services/
│   │   ├── tvmEngine.ts       # Exact Financial Solvers (PV, FV, PMT, N, I/Y, NPV, IRR)
│   │   ├── scoringService.ts  # Analytics, Classifications & Pacing Engine
│   │   ├── randomizationService.ts # Topic-Weighted Randomizer & Interleaving Engine
│   │   ├── questionService.ts # Question Bank Management & Persistence
│   │   └── storageService.ts  # Local Storage Session & History Cache
│   ├── tests/
│   │   ├── tvmEngine.test.ts  # Financial Math Unit Tests
│   │   └── randomizationAndScoring.test.ts # Scoring & Weight Balance Tests
│   ├── types/
│   │   └── index.ts           # Strict TypeScript Type Definitions
│   ├── App.tsx                # Central State Machine Controller
│   ├── main.tsx               # Application Entry Point
│   └── index.css              # Tailwind CSS v4 & CBT Print Styles
├── package.json
├── tsconfig.json
└── vite.config.ts
```

---

## 📜 Disclaimer
This simulator is an independent educational practice tool and is not affiliated with, endorsed by, or sponsored by CFA Institute. CFA® and Chartered Financial Analyst® are registered trademarks owned by CFA Institute.
