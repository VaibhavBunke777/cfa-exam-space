import { describe, it, expect } from 'vitest';
import { ALL_TOPICS } from '../types';
import { StorageService } from '../services/storageService';
import { QuestionService } from '../services/questionService';
import { RandomizationService } from '../services/randomizationService';
import { MOCK_1_QUESTIONS, MOCK_2_QUESTIONS, MOCK_3_QUESTIONS, MOCK_4_QUESTIONS, MOCK_5_QUESTIONS } from '../data/seedQuestions';

describe('CFA 2025/2026 Resource-Driven Question Bank & Exam Realism Tests', () => {
  const allQuestions = QuestionService.getAllQuestions();

  it('verifies all 5 Full Mocks contain exactly 180 official questions with valid choices', () => {
    const mocks = [
      { name: 'Mock 1', qs: MOCK_1_QUESTIONS },
      { name: 'Mock 2', qs: MOCK_2_QUESTIONS },
      { name: 'Mock 3', qs: MOCK_3_QUESTIONS },
      { name: 'Mock 4', qs: MOCK_4_QUESTIONS },
      { name: 'Mock 5', qs: MOCK_5_QUESTIONS },
    ];

    for (const m of mocks) {
      expect(m.qs.length).toBe(180);
      for (const q of m.qs) {
        expect(q.questionText.trim().length).toBeGreaterThan(10);
        expect(q.choices.A.trim().length).toBeGreaterThan(0);
        expect(q.choices.B.trim().length).toBeGreaterThan(0);
        expect(q.choices.C.trim().length).toBeGreaterThan(0);
        expect(['A', 'B', 'C']).toContain(q.correctAnswer);
        expect(q.explanation.trim().length).toBeGreaterThan(10);
      }
    }
  });

  it('verifies that NO question provides a formula to solve the question during the exam', () => {
    for (const q of allQuestions) {
      // Question object must not contain a formula giveaway property
      expect(q.formula).toBeUndefined();

      // Question stem must not provide formula spoon-feeding
      const stemLower = q.questionText.toLowerCase();
      expect(stemLower).not.toContain('(formula:');
      expect(stemLower).not.toContain('[formula:');
    }
  });

  it('verifies all 10 topics have 2 distinct mocks and a practice session with zero overlap', () => {
    expect(ALL_TOPICS.length).toBe(10);

    for (const topic of ALL_TOPICS) {
      // 1. Topic Mock 1
      const mock1Result = RandomizationService.buildExamQuestions(allQuestions, {
        mode: 'topic_mock',
        topicName: topic,
        topicMockNumber: 1,
        realism: 'strict',
        questionCount: 25,
        session1TimeLimitSec: 2280,
        session2TimeLimitSec: 0,
        breakDurationSec: 0,
        randomizeQuestions: false,
        randomizeChoices: false,
        instantFeedback: false
      });

      // 2. Topic Mock 2
      const mock2Result = RandomizationService.buildExamQuestions(allQuestions, {
        mode: 'topic_mock',
        topicName: topic,
        topicMockNumber: 2,
        realism: 'strict',
        questionCount: 25,
        session1TimeLimitSec: 2280,
        session2TimeLimitSec: 0,
        breakDurationSec: 0,
        randomizeQuestions: false,
        randomizeChoices: false,
        instantFeedback: false
      });

      // 3. Practice Session
      const practiceResult = RandomizationService.buildExamQuestions(allQuestions, {
        mode: 'topic_mock',
        topicName: topic,
        topicMockNumber: 3,
        realism: 'practice',
        questionCount: 25,
        session1TimeLimitSec: 0,
        session2TimeLimitSec: 0,
        breakDurationSec: 0,
        randomizeQuestions: false,
        randomizeChoices: false,
        instantFeedback: true
      });

      expect(mock1Result.session1.length).toBe(25);
      expect(mock2Result.session1.length).toBe(25);
      expect(practiceResult.session1.length).toBe(25);

      const mock1Ids = new Set(mock1Result.session1.map(q => q.id));
      const mock2Ids = new Set(mock2Result.session1.map(q => q.id));
      const practiceIds = new Set(practiceResult.session1.map(q => q.id));

      // Overlap between Mock 1 and Mock 2 must be 0
      const overlapM1M2 = [...mock1Ids].filter(id => mock2Ids.has(id));
      expect(overlapM1M2.length, `${topic}: Overlap between Mock 1 and Mock 2`).toBe(0);

      // Overlap between Mock 1 and Practice must be 0
      const overlapM1Prac = [...mock1Ids].filter(id => practiceIds.has(id));
      expect(overlapM1Prac.length, `${topic}: Overlap between Mock 1 and Practice`).toBe(0);

      // Overlap between Mock 2 and Practice must be 0
      const overlapM2Prac = [...mock2Ids].filter(id => practiceIds.has(id));
      expect(overlapM2Prac.length, `${topic}: Overlap between Mock 2 and Practice`).toBe(0);

      // CRITICAL: Verify ZERO questions from Mock 1 are ever leaked into Topic Mock 1, Topic Mock 2, or Practice Session
      const allTopicMockIds = [...mock1Ids, ...mock2Ids, ...practiceIds];
      const m1Leaked = allTopicMockIds.filter(id => id.startsWith('MOCK1-'));
      expect(m1Leaked.length, `${topic}: Questions leaked from Mock 1`).toBe(0);
    }
  });

  it('verifies that un-mocked questions are included in Topic Mocks and excess flow into instant-feedback Practice Sessions', () => {
    // Check FSA: has 225 un-mocked questions -> 25 in Mock 1, 25 in Mock 2, 175 in Practice Session
    const fsaPracticeResult = RandomizationService.buildExamQuestions(allQuestions, {
      mode: 'topic_mock',
      topicName: 'Financial Statement Analysis',
      topicMockNumber: 3,
      realism: 'practice',
      questionCount: 175,
      session1TimeLimitSec: 0,
      session2TimeLimitSec: 0,
      breakDurationSec: 0,
      randomizeQuestions: false,
      randomizeChoices: false,
      instantFeedback: true
    });
    expect(fsaPracticeResult.session1.length).toBe(175);
    expect(fsaPracticeResult.session1.every(q => !q.id.startsWith('MOCK1-'))).toBe(true);

    // Check Equities: has 199 un-mocked questions -> 25 in Mock 1, 25 in Mock 2, 149 in Practice Session
    const eqPracticeResult = RandomizationService.buildExamQuestions(allQuestions, {
      mode: 'topic_mock',
      topicName: 'Equities',
      topicMockNumber: 3,
      realism: 'practice',
      questionCount: 149,
      session1TimeLimitSec: 0,
      session2TimeLimitSec: 0,
      breakDurationSec: 0,
      randomizeQuestions: false,
      randomizeChoices: false,
      instantFeedback: true
    });
    expect(eqPracticeResult.session1.length).toBe(149);
    expect(eqPracticeResult.session1.every(q => !q.id.startsWith('MOCK1-'))).toBe(true);

    // Check Portfolio Construction: has 167 un-mocked questions -> 25 in Mock 1, 25 in Mock 2, 117 in Practice Session
    const pmPracticeResult = RandomizationService.buildExamQuestions(allQuestions, {
      mode: 'topic_mock',
      topicName: 'Portfolio Construction',
      topicMockNumber: 3,
      realism: 'practice',
      questionCount: 117,
      session1TimeLimitSec: 0,
      session2TimeLimitSec: 0,
      breakDurationSec: 0,
      randomizeQuestions: false,
      randomizeChoices: false,
      instantFeedback: true
    });
    expect(pmPracticeResult.session1.length).toBe(117);
    expect(pmPracticeResult.session1.every(q => !q.id.startsWith('MOCK1-'))).toBe(true);
  });

  it('verifies that questions requiring tables, financial figures, or exhibits have complete information present', () => {
    // 1. Check Mock 1 Session 1 Question 34 (Economics short-run vs long-run shutdown)
    const q34 = allQuestions.find(q => q.id === 'MOCK1-S1-Q034');
    expect(q34).toBeDefined();
    expect(q34!.topic).toBe('Economics');
    expect(q34!.questionType).toBe('table');
    expect(q34!.tableData).toBeDefined();
    expect(JSON.stringify(q34!.tableData)).toContain('Total revenue');
    expect(JSON.stringify(q34!.tableData)).toContain('Total variable costs');
    expect(JSON.stringify(q34!.tableData)).toContain('Total fixed costs');

    // 2. Check Mock 1 Session 1 Question 30 (FSA liabilities from ROE, ROA, assets)
    const q30 = allQuestions.find(q => q.id === 'MOCK1-S1-Q030');
    expect(q30).toBeDefined();
    expect(q30!.tableData).toBeDefined();
    expect(JSON.stringify(q30!.tableData)).toContain('ROE');
    expect(JSON.stringify(q30!.tableData)).toContain('ROA');
    expect(JSON.stringify(q30!.tableData)).toContain('Average total assets');

    // 3. Check Mock 1 Session 1 Question 38 (Quant regression hypothesis testing)
    const q38 = allQuestions.find(q => q.id === 'MOCK1-S1-Q038');
    expect(q38).toBeDefined();
    expect(q38!.tableData).toBeDefined();
    expect(JSON.stringify(q38!.tableData)).toContain('Intercept');
    expect(JSON.stringify(q38!.tableData)).toContain('Inflation rate');
    expect(q38!.questionText).toContain('Critical t-values');

    // 4. Check Mock 3 Session 2 Question 10 (Portfolio variance 2 assets)
    const q10 = allQuestions.find(q => q.id === 'MOCK3-S2-Q010');
    expect(q10).toBeDefined();
    expect(q10!.topic).toBe('Portfolio Construction');
    expect(q10!.tableData).toBeDefined();
    expect(JSON.stringify(q10!.tableData)).toContain('Asset 1');
    expect(JSON.stringify(q10!.tableData)).toContain('Asset 2');
  });

  it('verifies pause and resume persistence preserves remaining seconds without loss of time', () => {
    const testAttemptId = 'TEST-PAUSE-123';
    StorageService.saveActiveExam({
      id: testAttemptId,
      state: 'SESSION_1',
      config: {
        mode: 'full_mock',
        realism: 'strict',
        questionCount: 180,
        session1TimeLimitSec: 8100,
        session2TimeLimitSec: 8100,
        breakDurationSec: 1800,
        randomizeQuestions: false,
        randomizeChoices: false,
        instantFeedback: false
      },
      session1Questions: [allQuestions[0]],
      session2Questions: [],
      session1Answers: {},
      session2Answers: {},
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1StartedAt: Date.now() - 60000,
      session1EndsAt: Date.now() + 5400000,
      session1SubmittedAt: null,
      session1TimeSpentSec: 60,
      session2StartedAt: null,
      session2EndsAt: null,
      session2SubmittedAt: null,
      session2TimeSpentSec: 0,
      breakStartedAt: null,
      breakEndsAt: null,
      breakTimeSpentSec: 0,
      currentQuestionIndex: 0,
      activeSession: 1,
      focusLostCount: 0,
      isPaused: true,
      pausedAt: Date.now(),
      totalPausedDurationMs: 0,
      savedRemainingSec: 5340
    });

    const active = StorageService.getActiveExam();
    expect(active).toBeDefined();
    expect(active?.isPaused).toBe(true);
    expect(active?.savedRemainingSec).toBe(5340);

    StorageService.clearActiveExam();
  });
});
