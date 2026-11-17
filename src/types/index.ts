export type CFASession1Topic =
  | 'Ethical and Professional Standards'
  | 'Quantitative Methods'
  | 'Economics'
  | 'Financial Statement Analysis'
  | 'Corporate Finance';

export type CFASession2Topic =
  | 'Equities'
  | 'Fixed Income'
  | 'Derivatives and Risk Management'
  | 'Alternative Investments'
  | 'Portfolio Construction';

export type CFATopic = CFASession1Topic | CFASession2Topic;

export const SESSION_1_TOPICS: CFASession1Topic[] = [
  'Ethical and Professional Standards',
  'Quantitative Methods',
  'Economics',
  'Financial Statement Analysis',
  'Corporate Finance'
];

export const SESSION_2_TOPICS: CFASession2Topic[] = [
  'Equities',
  'Fixed Income',
  'Derivatives and Risk Management',
  'Alternative Investments',
  'Portfolio Construction'
];

export const ALL_TOPICS: CFATopic[] = [...SESSION_1_TOPICS, ...SESSION_2_TOPICS];

export interface TopicWeightRange {
  min: number; // e.g. 0.10
  max: number; // e.g. 0.15
  defaultPct: number; // e.g. 0.122
  defaultCount180: number; // integer count in 180-question mock
  session: 1 | 2;
}

export const OFFICIAL_2026_TOPIC_WEIGHTS: Record<CFATopic, TopicWeightRange> = {
  'Ethical and Professional Standards': { min: 0.10, max: 0.15, defaultPct: 0.1222, defaultCount180: 22, session: 1 },
  'Quantitative Methods': { min: 0.11, max: 0.14, defaultPct: 0.1222, defaultCount180: 22, session: 1 },
  'Economics': { min: 0.06, max: 0.09, defaultPct: 0.0778, defaultCount180: 14, session: 1 },
  'Financial Statement Analysis': { min: 0.11, max: 0.14, defaultPct: 0.1222, defaultCount180: 22, session: 1 },
  'Corporate Finance': { min: 0.06, max: 0.09, defaultPct: 0.0556, defaultCount180: 10, session: 1 },
  'Equities': { min: 0.11, max: 0.14, defaultPct: 0.1222, defaultCount180: 22, session: 2 },
  'Fixed Income': { min: 0.11, max: 0.14, defaultPct: 0.1222, defaultCount180: 22, session: 2 },
  'Derivatives and Risk Management': { min: 0.06, max: 0.09, defaultPct: 0.0778, defaultCount180: 14, session: 2 },
  'Alternative Investments': { min: 0.06, max: 0.09, defaultPct: 0.0778, defaultCount180: 14, session: 2 },
  'Portfolio Construction': { min: 0.08, max: 0.12, defaultPct: 0.1000, defaultCount180: 18, session: 2 }
};

export type ChoiceKey = 'A' | 'B' | 'C';

export type QuestionDifficulty = 'Easy' | 'Medium' | 'Hard';

export type QuestionType = 'standard' | 'table' | 'formula' | 'chart' | 'calculation';

export interface QuestionTableData {
  headers: string[];
  rows: (string | number)[][];
  caption?: string;
  alignments?: ('left' | 'center' | 'right')[];
  intro?: string;
  prompt?: string;
}

export interface QuestionChartData {
  type: 'bar' | 'line' | 'yield_curve' | 'payoff';
  title: string;
  labels: string[];
  datasets: {
    label: string;
    values: number[];
    color?: string;
  }[];
  xLabel?: string;
  yLabel?: string;
}

export interface Question {
  id: string;
  session: 1 | 2;
  topic: CFATopic;
  subtopic: string;
  difficulty: QuestionDifficulty;
  questionText: string;
  questionType: QuestionType;
  choices: {
    A: string;
    B: string;
    C: string;
  };
  correctAnswer: ChoiceKey;
  explanation: string;
  formula?: string;
  tableData?: QuestionTableData | null;
  chartData?: QuestionChartData;
  source?: string;
  tags: string[];
  isSeed?: boolean;
  topicPartition?: 'Topic Mock 1' | 'Topic Mock 2' | 'Topic Practice Session';
}

export type QuestionDisplayStatus =
  | 'unanswered'
  | 'answered'
  | 'marked'
  | 'answered_and_marked'
  | 'current';

export interface QuestionTiming {
  openedAt: number;
  lastVisitedAt: number;
  totalTimeSpentMs: number;
  visitCount: number;
}

export type ExamMode = 'full_mock' | 'session_1_only' | 'session_2_only' | 'custom_practice' | 'topic_mock';
export type ExamRealismMode = 'strict' | 'standard' | 'practice';

export interface ExamConfig {
  mockExamNumber?: 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | "dynamic";
  topicName?: CFATopic;
  topicMockNumber?: 1 | 2 | 3;
  mode: ExamMode;
  realism: ExamRealismMode;
  questionCount: number; // e.g. 180, 90, 60, 30
  session1TimeLimitSec: number; // default 135 * 60 = 8100
  session2TimeLimitSec: number; // default 135 * 60 = 8100
  breakDurationSec: number; // default 30 * 60 = 1800 (or 0, 600, 1200)
  randomizeQuestions: boolean;
  randomizeChoices: boolean;
  instantFeedback: boolean; // only in practice mode
  customTopics?: CFATopic[];
  customDifficulty?: QuestionDifficulty | 'Mixed';
}

export type ExamState =
  | 'NOT_STARTED'
  | 'INSTRUCTIONS'
  | 'TUTORIAL'
  | 'SESSION_1'
  | 'SESSION_1_SUBMITTED'
  | 'BREAK'
  | 'SESSION_2'
  | 'SESSION_2_SUBMITTED'
  | 'COMPLETED'
  | 'RESULTS'
  | 'REVIEW'
  | 'HISTORY'
  | 'TOPIC_MASTERY'
  | 'PRACTICE_QUIZ'
  | 'ADMIN';

export type QuestionPoolFilter = 'UNATTEMPTED_ONLY' | 'ALL' | 'INCORRECT_ONLY' | 'ATTEMPTED_ONLY';

export interface PracticeQuizConfig {
  questionCount: number;
  topics?: CFATopic[];
  difficulty?: QuestionDifficulty | 'Mixed';
  autoAdvanceSeconds?: number; // 0 = manual
  randomizeChoices?: boolean;
  includeMocks?: boolean;
  includeCurriculum?: boolean;
  poolFilter?: QuestionPoolFilter;
  excludeQuestionIds?: string[];
  specificQuestionIds?: string[];
}

export interface QuestionAttemptRecord {
  questionId: string;
  topic: CFATopic;
  difficulty?: QuestionDifficulty;
  lastOutcome: 'CORRECT' | 'INCORRECT';
  lastAnswer: ChoiceKey;
  timesAttempted: number;
  timesCorrect: number;
  timesIncorrect: number;
  lastAttemptedAt: number;
  attemptedInMock?: boolean;
  attemptedInPracticeQuiz?: boolean;
  mockOutcome?: 'CORRECT' | 'INCORRECT';
  mockAnswer?: ChoiceKey;
  quizOutcome?: 'CORRECT' | 'INCORRECT';
  quizAnswer?: ChoiceKey;
}

export interface QuestionBankProgressStats {
  totalQuestions: number; // 2,810
  totalAttempted: number;
  totalUnattempted: number;
  totalCorrect: number;
  totalIncorrect: number;
  overallAccuracyPct: number;
  mockStats: {
    attempted: number;
    correct: number;
    incorrect: number;
    accuracyPct: number;
  };
  quizStats: {
    attempted: number;
    correct: number;
    incorrect: number;
    accuracyPct: number;
  };
  bothCount: number;
  mockOnlyCount: number;
  quizOnlyCount: number;
  topicStats: Record<CFATopic, {
    total: number;
    attempted: number;
    unattempted: number;
    correct: number;
    incorrect: number;
    accuracyPct: number;
    mockAttempted: number;
    mockCorrect: number;
    mockIncorrect: number;
    quizAttempted: number;
    quizCorrect: number;
    quizIncorrect: number;
  }>;
}

export type PerformanceClassification =
  | 'Excellent'
  | 'Strong'
  | 'Developing'
  | 'Needs Improvement';

export interface TopicMetric {
  topic: CFATopic;
  session: 1 | 2;
  total: number;
  attempted: number;
  correct: number;
  incorrect: number;
  unanswered: number;
  scorePercent: number;
  timeSpentSec: number;
  avgTimeSec: number;
  classification: PerformanceClassification;
}

export interface DifficultyMetric {
  difficulty: QuestionDifficulty;
  total: number;
  attempted: number;
  correct: number;
  scorePercent: number;
  avgTimeSec: number;
}

export interface ExamResult {
  overall: {
    total: number;
    attempted: number;
    correct: number;
    incorrect: number;
    unanswered: number;
    scorePercent: number;
    timeSpentSec: number;
    avgTimePerQuestionSec: number;
    classification: PerformanceClassification;
  };
  session1: {
    total: number;
    attempted: number;
    correct: number;
    incorrect: number;
    unanswered: number;
    scorePercent: number;
    timeSpentSec: number;
    avgTimePerQuestionSec?: number;
  };
  session2: {
    total: number;
    attempted: number;
    correct: number;
    incorrect: number;
    unanswered: number;
    scorePercent: number;
    timeSpentSec: number;
    avgTimePerQuestionSec?: number;
  };
  topicPerformance: Record<string, TopicMetric>;
  difficultyPerformance: Record<QuestionDifficulty, DifficultyMetric>;
  strongestTopics: string[];
  weakestTopics: string[];
  insights: string[];
  timeInsights: string[];
  fastestQuestionId?: string;
  slowestQuestionId?: string;
  fastestTimeSec?: number;
  slowestTimeSec?: number;
}

export interface ExamAttempt {
  id: string;
  name: string;
  createdAt: number;
  completedAt: number;
  config: ExamConfig;
  session1Questions: Question[];
  session2Questions: Question[];
  session1Answers: Record<string, ChoiceKey>;
  session2Answers: Record<string, ChoiceKey>;
  session1Marked: Record<string, boolean>;
  session2Marked: Record<string, boolean>;
  timing: Record<string, QuestionTiming>;
  session1TimeSpentSec: number;
  session2TimeSpentSec: number;
  breakTimeSpentSec: number;
  focusLostCount: number;
  result: ExamResult;
}

export interface TVMState {
  n: number | null;
  iY: number | null;
  pv: number | null;
  pmt: number | null;
  fv: number | null;
  mode: 'END' | 'BGN';
  pY: number; // payments per year
  cY: number; // compounding per year
}

export interface CashFlowItem {
  id: string;
  cf: number;
  freq: number;
}
