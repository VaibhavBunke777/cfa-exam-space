import { CFATopic, ChoiceKey, ExamAttempt, Question } from '../types';
import { InFlightExamState } from './storageService';
import {
  SECRET_SAUCE_LOS_LIST,
  TOPIC_TO_LOS_MAP,
  SecretSauceLOS
} from '../data/secretSauceLOS';

export interface LOSPerformanceMetric {
  los: SecretSauceLOS;
  total: number;
  correct: number;
  incorrect: number;
  unanswered: number;
  scorePercent: number;
  errorRatio: number; // Ratio of incorrect + unanswered to total questions (0.0 to 1.0)
  errorPercent: number; // Math.round(errorRatio * 100)
  isWeak: boolean;
  missedQuestionNumbers: number[];
  questionIds: string[];
  incorrectQuestionIds: string[];

  // Comparative fields (last mock vs prior mocks)
  lastMockTotal?: number;
  lastMockCorrect?: number;
  lastMockIncorrect?: number;
  lastMockErrorRatio?: number;
  lastMockErrorPercent?: number;
  lastMockScorePercent?: number;
  priorMocksScorePercent?: number;
  priorMocksErrorPercent?: number;
  priorMocksTotal?: number;
  priorMocksIncorrect?: number;
  comparisonStatus?: 'newly_weak' | 'persistently_weak' | 'improved' | 'steady' | 'newly_tested';
}

export interface TopicLOSSummary {
  topic: CFATopic;
  totalQuestions: number;
  correct: number;
  scorePercent: number;
  weakLOS: LOSPerformanceMetric[];
  allLOS: LOSPerformanceMetric[];
}

export interface AttemptLOSAnalysis {
  attemptId: string;
  attemptName: string;
  totalTestedLOS: number;
  weakLOSCount: number;
  strongLOSCount: number;
  allTestedLOS: LOSPerformanceMetric[];
  weakLOS: LOSPerformanceMetric[];
  byTopic: Record<CFATopic, TopicLOSSummary>;
}

export interface MockAttemptFilterOption {
  id: string;
  name: string;
  completedAt: number;
  mockExamNumber?: number | 'dynamic';
  mode: string;
  questionCount: number;
  scorePercent: number;
  isLatest: boolean;
  isCompleted: boolean;
}

export interface CollectiveLOSAnalysis {
  totalAttemptsAnalyzed: number;
  totalQuestionsAnalyzed: number;
  totalDistinctLOSTested: number;
  totalWeakLOSCount: number;
  topWeakestLOS: LOSPerformanceMetric[];
  allTestedLOS: LOSPerformanceMetric[];
  byTopic: Record<CFATopic, TopicLOSSummary>;

  // Available mocks and active filters
  availableMocks: MockAttemptFilterOption[];
  selectedMockIds: string[];

  // Comparative insights against last mock
  lastAttemptName?: string;
  lastAttemptDate?: string;
  comparisonAvailable: boolean;
  comparisonAreasToImprove: LOSPerformanceMetric[];
  persistentlyWeakCount: number;
  newlyWeakCount: number;
  improvedCount: number;
}

// In-memory cache for deterministic question-to-LOS mappings
const questionLOSCache = new Map<string, SecretSauceLOS>();

export class LOSAnalysisService {
  /**
   * Maps any Question deterministically to its exact Schweser Secret Sauce LOS (1–93)
   * using subtopic, tags, explanation tail, and keyword heuristics.
   */
  static getQuestionLOS(q: Question): SecretSauceLOS {
    if (!q) return SECRET_SAUCE_LOS_LIST[0];

    const cacheKey = q.id || `${q.topic}_${q.subtopic}_${q.questionText.slice(0, 40)}`;
    if (questionLOSCache.has(cacheKey)) {
      return questionLOSCache.get(cacheKey)!;
    }

    const topicCandidates = TOPIC_TO_LOS_MAP[q.topic] || SECRET_SAUCE_LOS_LIST;

    const subLower = (q.subtopic || '').toLowerCase().trim();
    const tagsLower = (q.tags || []).map(t => t.toLowerCase().trim());
    const expTail = (q.explanation || '').slice(-300).toLowerCase();
    const expFull = (q.explanation || '').toLowerCase();
    const stemLower = (q.questionText || '').toLowerCase();

    let bestLOS = topicCandidates[0] || SECRET_SAUCE_LOS_LIST[0];
    let highestScore = -1;

    for (const los of topicCandidates) {
      let score = 0;
      const titleLower = los.title.toLowerCase();

      // 1. Direct or partial match with subtopic
      if (subLower === titleLower) {
        score += 150;
      } else if (subLower.length > 5 && (titleLower.includes(subLower) || subLower.includes(titleLower))) {
        score += 110;
      }

      // 2. Explanation tail match (CFA mock solutions append official module name at the end)
      if (expTail.includes(titleLower)) {
        score += 120;
      } else if (expFull.includes(titleLower)) {
        score += 40;
      }

      // 3. Tags match
      for (const t of tagsLower) {
        if (t === titleLower) {
          score += 100;
        } else if (t.length > 5 && (titleLower.includes(t) || t.includes(titleLower))) {
          score += 60;
        }
      }

      // 4. Aliases scoring
      for (const alias of los.aliases) {
        const aLower = alias.toLowerCase();
        if (subLower === aLower) {
          score += 90;
        } else if (subLower.includes(aLower)) {
          score += 50;
        }

        if (expTail.includes(aLower)) {
          score += 60;
        } else if (expFull.includes(aLower)) {
          score += 15;
        }

        if (stemLower.includes(aLower)) {
          score += 10;
        }
      }

      if (score > highestScore) {
        highestScore = score;
        bestLOS = los;
      }
    }

    questionLOSCache.set(cacheKey, bestLOS);
    return bestLOS;
  }

  /**
   * Analyzes an individual ExamAttempt to determine performance across all tested LOS.
   * Can be filtered by Session 1, Session 2, or ALL questions.
   */
  static analyzeAttemptLOS(attempt: ExamAttempt, sessionFilter?: 'ALL' | 1 | 2): AttemptLOSAnalysis {
    let questions: Question[] = [];
    let answers: Record<string, ChoiceKey> = {};

    if (sessionFilter === 1) {
      questions = attempt.session1Questions || [];
      answers = attempt.session1Answers || {};
    } else if (sessionFilter === 2) {
      questions = attempt.session2Questions || [];
      answers = attempt.session2Answers || {};
    } else {
      questions = [...(attempt.session1Questions || []), ...(attempt.session2Questions || [])];
      answers = { ...(attempt.session1Answers || {}), ...(attempt.session2Answers || {}) };
    }

    return this.evaluateQuestionsLOS(attempt.id, attempt.name, questions, answers);
  }

  /**
   * Core evaluator that aggregates questions & user answers into structured LOS metrics.
   */
  static evaluateQuestionsLOS(
    attemptId: string,
    attemptName: string,
    questions: Question[],
    answers: Record<string, ChoiceKey>
  ): AttemptLOSAnalysis {
    const losMap = new Map<string, {
      los: SecretSauceLOS;
      total: number;
      correct: number;
      incorrect: number;
      unanswered: number;
      missedQuestionNumbers: number[];
      questionIds: string[];
      incorrectQuestionIds: string[];
    }>();

    questions.forEach((q, idx) => {
      const qNum = idx + 1;
      const los = this.getQuestionLOS(q);
      const userAns = answers[q.id];
      const isCorrect = userAns === q.correctAnswer;
      const isUnanswered = !userAns;

      if (!losMap.has(los.id)) {
        losMap.set(los.id, {
          los,
          total: 0,
          correct: 0,
          incorrect: 0,
          unanswered: 0,
          missedQuestionNumbers: [],
          questionIds: [],
          incorrectQuestionIds: []
        });
      }

      const entry = losMap.get(los.id)!;
      entry.total += 1;
      entry.questionIds.push(q.id);

      if (isCorrect) {
        entry.correct += 1;
      } else {
        if (isUnanswered) {
          entry.unanswered += 1;
        } else {
          entry.incorrect += 1;
        }
        entry.missedQuestionNumbers.push(qNum);
        entry.incorrectQuestionIds.push(q.id);
      }
    });

    const allTestedLOS: LOSPerformanceMetric[] = Array.from(losMap.values()).map(e => {
      const scorePercent = e.total > 0 ? Math.round((e.correct / e.total) * 100) : 0;
      const errorRatio = e.total > 0 ? (e.total - e.correct) / e.total : 0;
      const errorPercent = Math.round(errorRatio * 100);
      // An LOS is considered weak if accuracy is below 70% or if there were errors
      const isWeak = scorePercent < 70 || errorRatio > 0.3;

      return {
        los: e.los,
        total: e.total,
        correct: e.correct,
        incorrect: e.incorrect,
        unanswered: e.unanswered,
        scorePercent,
        errorRatio,
        errorPercent,
        isWeak,
        missedQuestionNumbers: e.missedQuestionNumbers,
        questionIds: e.questionIds,
        incorrectQuestionIds: e.incorrectQuestionIds
      };
    });

    // Sort weak LOS in strictly descending order of incorrect answers ratio:
    // Highest error ratio first, then highest error count, then total tested, then lesson number
    const weakLOS = allTestedLOS
      .filter(l => l.isWeak)
      .sort((a, b) => {
        if (b.errorRatio !== a.errorRatio) {
          return b.errorRatio - a.errorRatio;
        }
        if (b.incorrect !== a.incorrect) {
          return b.incorrect - a.incorrect;
        }
        if (b.total !== a.total) {
          return b.total - a.total;
        }
        return a.los.number - b.los.number;
      });

    // Group by CFA Topic
    const byTopic: Record<CFATopic, TopicLOSSummary> = {} as any;

    const allTopics: CFATopic[] = [
      'Ethical and Professional Standards',
      'Quantitative Methods',
      'Economics',
      'Financial Statement Analysis',
      'Corporate Finance',
      'Equities',
      'Fixed Income',
      'Derivatives and Risk Management',
      'Alternative Investments',
      'Portfolio Construction'
    ];

    allTopics.forEach(topic => {
      const topicLOS = allTestedLOS.filter(l => l.los.topic === topic);
      const totalQuestions = topicLOS.reduce((sum, l) => sum + l.total, 0);
      const correct = topicLOS.reduce((sum, l) => sum + l.correct, 0);
      const scorePercent = totalQuestions > 0 ? Math.round((correct / totalQuestions) * 100) : 0;
      const topicWeak = topicLOS
        .filter(l => l.isWeak)
        .sort((a, b) => {
          if (b.errorRatio !== a.errorRatio) return b.errorRatio - a.errorRatio;
          return b.incorrect - a.incorrect;
        });

      byTopic[topic] = {
        topic,
        totalQuestions,
        correct,
        scorePercent,
        weakLOS: topicWeak,
        allLOS: topicLOS
      };
    });

    return {
      attemptId,
      attemptName,
      totalTestedLOS: allTestedLOS.length,
      weakLOSCount: weakLOS.length,
      strongLOSCount: allTestedLOS.length - weakLOS.length,
      allTestedLOS,
      weakLOS,
      byTopic
    };
  }

  /**
   * Aggregates collective performance across historical attempts and in-flight completed sessions.
   * Supports filtering by specific selected mock IDs, arranges weak lessons in strictly descending
   * error ratio, and provides comparative analysis against the candidate's last mock.
   */
  static analyzeCollectiveLOS(
    attempts: ExamAttempt[],
    inFlightExams?: InFlightExamState[],
    selectedAttemptIds?: string[]
  ): CollectiveLOSAnalysis {
    // 1. Gather all available mock attempts and completed in-flight exams
    const availableMocks: MockAttemptFilterOption[] = [];

    attempts.forEach(attempt => {
      const qCount = (attempt.session1Questions?.length || 0) + (attempt.session2Questions?.length || 0);
      const scorePct = attempt.result?.overall?.scorePercent ?? 0;
      const compDate = attempt.completedAt || attempt.createdAt || Date.now();
      const mockNum = attempt.config.mockExamNumber;
      const isS1Only = attempt.config.mode === 'session_1_only' || (attempt.session2Questions?.length || 0) === 0;
      const name = attempt.name || (mockNum ? `Mock Exam ${mockNum}${isS1Only ? ' (Session 1)' : ''}` : 'Full Mock Exam');

      availableMocks.push({
        id: attempt.id,
        name,
        completedAt: compDate,
        mockExamNumber: mockNum,
        mode: attempt.config.mode,
        questionCount: qCount,
        scorePercent: scorePct,
        isLatest: false,
        isCompleted: true
      });
    });

    if (inFlightExams && inFlightExams.length > 0) {
      inFlightExams.forEach(inFlight => {
        const alreadyInHistory = attempts.some(
          a => a.id.startsWith(inFlight.id) || (a.config.mockExamNumber && a.config.mockExamNumber === inFlight.config.mockExamNumber)
        );
        if (!alreadyInHistory && (inFlight.state === 'BREAK' || inFlight.state === 'SESSION_2')) {
          const s1Qs = inFlight.session1Questions || [];
          const s1Ans = inFlight.session1Answers || {};
          let s1Correct = 0;
          s1Qs.forEach(q => {
            if (s1Ans[q.id] === q.correctAnswer) s1Correct++;
          });
          const s1Pct = s1Qs.length > 0 ? Math.round((s1Correct / s1Qs.length) * 100) : 0;
          const mockNum = inFlight.config.mockExamNumber;
          const name = mockNum ? `Mock Exam ${mockNum} (Session 1 In-Progress)` : 'In-Progress Exam';

          availableMocks.push({
            id: inFlight.id,
            name,
            completedAt: inFlight.session1StartedAt || Date.now(),
            mockExamNumber: mockNum,
            mode: 'session_1_only',
            questionCount: s1Qs.length,
            scorePercent: s1Pct,
            isLatest: false,
            isCompleted: false
          });
        }
      });
    }

    // Sort available mocks by completedAt descending (latest first)
    availableMocks.sort((a, b) => b.completedAt - a.completedAt);
    if (availableMocks.length > 0) {
      availableMocks[0].isLatest = true;
    }

    // Determine active mock filter: if selectedAttemptIds is provided and non-empty, filter to those; else all
    const activeSelectedIds = selectedAttemptIds && selectedAttemptIds.length > 0
      ? selectedAttemptIds
      : availableMocks.map(m => m.id);

    // Identify last mock attempt for comparative analysis
    const selectedMocks = availableMocks.filter(m => activeSelectedIds.includes(m.id));
    const lastMockOption = selectedMocks.length > 0 ? selectedMocks[0] : (availableMocks[0] || null);

    // Filter historical attempts and in-flight exams to active selection
    const activeAttempts = attempts.filter(a => activeSelectedIds.includes(a.id));
    const activeInFlight = (inFlightExams || []).filter(inf => {
      const alreadyInHistory = attempts.some(
        a => a.id.startsWith(inf.id) || (a.config.mockExamNumber && a.config.mockExamNumber === inf.config.mockExamNumber)
      );
      return !alreadyInHistory && (inf.state === 'BREAK' || inf.state === 'SESSION_2') && activeSelectedIds.includes(inf.id);
    });

    // 2. Aggregate cumulative question performance across active selection
    const aggregatedMap = new Map<string, {
      los: SecretSauceLOS;
      total: number;
      correct: number;
      incorrect: number;
      unanswered: number;
      questionIds: Set<string>;
      incorrectQuestionIds: Set<string>;
    }>();

    // Map questions for the last mock vs prior mocks for comparative delta
    const lastMockMap = new Map<string, { total: number; correct: number; incorrect: number }>();
    const priorMocksMap = new Map<string, { total: number; correct: number; incorrect: number }>();

    let totalQuestionsCount = 0;

    const recordQuestion = (
      q: Question,
      userAns: ChoiceKey | undefined,
      isLastMock: boolean
    ) => {
      if (!q || !q.id) return;
      const los = this.getQuestionLOS(q);

      if (!aggregatedMap.has(los.id)) {
        aggregatedMap.set(los.id, {
          los,
          total: 0,
          correct: 0,
          incorrect: 0,
          unanswered: 0,
          questionIds: new Set(),
          incorrectQuestionIds: new Set()
        });
      }

      const entry = aggregatedMap.get(los.id)!;
      entry.total += 1;
      entry.questionIds.add(q.id);
      totalQuestionsCount += 1;

      const isCorrect = userAns === q.correctAnswer;
      if (isCorrect) {
        entry.correct += 1;
      } else {
        if (!userAns) {
          entry.unanswered += 1;
        } else {
          entry.incorrect += 1;
        }
        entry.incorrectQuestionIds.add(q.id);
      }

      // Record in last mock or prior mocks tracking
      const targetSubMap = isLastMock ? lastMockMap : priorMocksMap;
      if (!targetSubMap.has(los.id)) {
        targetSubMap.set(los.id, { total: 0, correct: 0, incorrect: 0 });
      }
      const subEntry = targetSubMap.get(los.id)!;
      subEntry.total += 1;
      if (isCorrect) {
        subEntry.correct += 1;
      } else {
        subEntry.incorrect += 1;
      }
    };

    // Process active attempts
    activeAttempts.forEach(attempt => {
      const isLast = lastMockOption ? attempt.id === lastMockOption.id : false;
      const allQs = [...(attempt.session1Questions || []), ...(attempt.session2Questions || [])];
      const allAnswers = { ...(attempt.session1Answers || {}), ...(attempt.session2Answers || {}) };

      allQs.forEach(q => {
        recordQuestion(q, allAnswers[q.id], isLast);
      });
    });

    // Process active in-flight exams
    activeInFlight.forEach(inFlight => {
      const isLast = lastMockOption ? inFlight.id === lastMockOption.id : false;
      const s1Qs = inFlight.session1Questions || [];
      const s1Ans = inFlight.session1Answers || {};

      s1Qs.forEach(q => {
        recordQuestion(q, s1Ans[q.id], isLast);
      });
    });

    // 3. Convert to LOSPerformanceMetric array with comparative intelligence
    const allTestedLOS: LOSPerformanceMetric[] = Array.from(aggregatedMap.values()).map(e => {
      const scorePercent = e.total > 0 ? Math.round((e.correct / e.total) * 100) : 0;
      const errorRatio = e.total > 0 ? (e.total - e.correct) / e.total : 0;
      const errorPercent = Math.round(errorRatio * 100);
      const isWeak = scorePercent < 70 || errorRatio > 0.3;

      // Comparative data
      const lastData = lastMockMap.get(e.los.id);
      const priorData = priorMocksMap.get(e.los.id);

      const lastMockTotal = lastData ? lastData.total : 0;
      const lastMockCorrect = lastData ? lastData.correct : 0;
      const lastMockIncorrect = lastData ? lastData.incorrect : 0;
      const lastMockScorePercent = lastMockTotal > 0 ? Math.round((lastMockCorrect / lastMockTotal) * 100) : undefined;
      const lastMockErrorRatio = lastMockTotal > 0 ? (lastMockTotal - lastMockCorrect) / lastMockTotal : 0;
      const lastMockErrorPercent = Math.round(lastMockErrorRatio * 100);

      const priorMocksTotal = priorData ? priorData.total : 0;
      const priorMocksCorrect = priorData ? priorData.correct : 0;
      const priorMocksIncorrect = priorData ? priorData.incorrect : 0;
      const priorMocksScorePercent = priorMocksTotal > 0 ? Math.round((priorMocksCorrect / priorMocksTotal) * 100) : undefined;
      const priorMocksErrorPercent = priorMocksScorePercent !== undefined ? 100 - priorMocksScorePercent : undefined;

      // Determine comparative status
      let comparisonStatus: 'newly_weak' | 'persistently_weak' | 'improved' | 'steady' | 'newly_tested' = 'steady';
      if (lastMockTotal > 0 && priorMocksTotal > 0) {
        if (lastMockScorePercent! < 70 && priorMocksScorePercent! < 70) {
          comparisonStatus = 'persistently_weak';
        } else if (lastMockScorePercent! < 70 && priorMocksScorePercent! >= 70) {
          comparisonStatus = 'newly_weak';
        } else if (lastMockScorePercent! >= 70 && priorMocksScorePercent! < 70) {
          comparisonStatus = 'improved';
        } else {
          comparisonStatus = 'steady';
        }
      } else if (lastMockTotal > 0) {
        comparisonStatus = lastMockScorePercent! < 70 ? 'newly_weak' : 'newly_tested';
      } else if (priorMocksTotal > 0) {
        comparisonStatus = priorMocksScorePercent! < 70 ? 'persistently_weak' : 'steady';
      }

      return {
        los: e.los,
        total: e.total,
        correct: e.correct,
        incorrect: e.incorrect,
        unanswered: e.unanswered,
        scorePercent,
        errorRatio,
        errorPercent,
        isWeak,
        missedQuestionNumbers: [],
        questionIds: Array.from(e.questionIds),
        incorrectQuestionIds: Array.from(e.incorrectQuestionIds),
        lastMockTotal,
        lastMockCorrect,
        lastMockIncorrect,
        lastMockErrorRatio,
        lastMockErrorPercent,
        lastMockScorePercent,
        priorMocksTotal,
        priorMocksIncorrect,
        priorMocksScorePercent,
        priorMocksErrorPercent,
        comparisonStatus
      };
    });

    // Sort weak LOS in strictly descending order of incorrect answers ratio
    const topWeakestLOS = allTestedLOS
      .filter(l => l.isWeak)
      .sort((a, b) => {
        // 1. Highest ratio of incorrect answers to total questions (descending: 100% -> 80% -> 67% -> 50%...)
        if (b.errorRatio !== a.errorRatio) {
          return b.errorRatio - a.errorRatio;
        }
        // 2. Highest number of incorrect answers
        if (b.incorrect !== a.incorrect) {
          return b.incorrect - a.incorrect;
        }
        // 3. Highest sample size tested
        if (b.total !== a.total) {
          return b.total - a.total;
        }
        return a.los.number - b.los.number;
      });

    // 4. Extract areas to improve in last mock (arranged in descending error ratio of the last mock)
    const comparisonAreasToImprove = allTestedLOS
      .filter(l => (l.lastMockTotal || 0) > 0 && (l.lastMockIncorrect || 0) > 0)
      .sort((a, b) => {
        // Descending error ratio in last mock
        if ((b.lastMockErrorRatio || 0) !== (a.lastMockErrorRatio || 0)) {
          return (b.lastMockErrorRatio || 0) - (a.lastMockErrorRatio || 0);
        }
        if ((b.lastMockIncorrect || 0) !== (a.lastMockIncorrect || 0)) {
          return (b.lastMockIncorrect || 0) - (a.lastMockIncorrect || 0);
        }
        if (b.errorRatio !== a.errorRatio) {
          return b.errorRatio - a.errorRatio;
        }
        return a.los.number - b.los.number;
      });

    const persistentlyWeakCount = allTestedLOS.filter(l => l.comparisonStatus === 'persistently_weak').length;
    const newlyWeakCount = allTestedLOS.filter(l => l.comparisonStatus === 'newly_weak').length;
    const improvedCount = allTestedLOS.filter(l => l.comparisonStatus === 'improved').length;

    // Group by CFA Topic
    const byTopic: Record<CFATopic, TopicLOSSummary> = {} as any;

    const allTopics: CFATopic[] = [
      'Ethical and Professional Standards',
      'Quantitative Methods',
      'Economics',
      'Financial Statement Analysis',
      'Corporate Finance',
      'Equities',
      'Fixed Income',
      'Derivatives and Risk Management',
      'Alternative Investments',
      'Portfolio Construction'
    ];

    allTopics.forEach(topic => {
      const topicLOS = allTestedLOS.filter(l => l.los.topic === topic);
      const totalQuestions = topicLOS.reduce((sum, l) => sum + l.total, 0);
      const correct = topicLOS.reduce((sum, l) => sum + l.correct, 0);
      const scorePercent = totalQuestions > 0 ? Math.round((correct / totalQuestions) * 100) : 0;
      const topicWeak = topicLOS
        .filter(l => l.isWeak)
        .sort((a, b) => {
          if (b.errorRatio !== a.errorRatio) return b.errorRatio - a.errorRatio;
          return b.incorrect - a.incorrect;
        });

      byTopic[topic] = {
        topic,
        totalQuestions,
        correct,
        scorePercent,
        weakLOS: topicWeak,
        allLOS: topicLOS
      };
    });

    const comparisonAvailable = availableMocks.length > 0;

    return {
      totalAttemptsAnalyzed: activeAttempts.length + activeInFlight.length,
      totalQuestionsAnalyzed: totalQuestionsCount,
      totalDistinctLOSTested: allTestedLOS.length,
      totalWeakLOSCount: topWeakestLOS.length,
      topWeakestLOS,
      allTestedLOS,
      byTopic,
      availableMocks,
      selectedMockIds: activeSelectedIds,
      lastAttemptName: lastMockOption ? lastMockOption.name : undefined,
      lastAttemptDate: lastMockOption ? new Date(lastMockOption.completedAt).toLocaleDateString() : undefined,
      comparisonAvailable,
      comparisonAreasToImprove,
      persistentlyWeakCount,
      newlyWeakCount,
      improvedCount
    };
  }
}
