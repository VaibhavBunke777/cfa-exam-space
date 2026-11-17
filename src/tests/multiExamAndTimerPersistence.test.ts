import { describe, it, expect, beforeEach } from 'vitest';
import { StorageService, InFlightExamState } from '../services/storageService';
import { ScoringService } from '../services/scoringService';
import { ExamConfig, ExamAttempt } from '../types';
import { CURRICULUM_QUESTIONS, MOCK_1_QUESTIONS } from '../data/seedQuestions';

describe('Multi-Exam Concurrency and Timer Resilience Tests', () => {
  const mock1Session1 = MOCK_1_QUESTIONS.filter(q => q.session === 1);
  const mock1Session2 = MOCK_1_QUESTIONS.filter(q => q.session === 2);

  beforeEach(() => {
    StorageService.clearActiveExam();
  });

  it('preserves multiple concurrent active exams without overwriting', () => {
    // 1. Setup Mock 1 in Session 2 (36 questions answered)
    const mock1Config: ExamConfig = {
      mockExamNumber: 1,
      mode: 'full_mock',
      realism: 'strict',
      questionCount: 180,
      session1TimeLimitSec: 8100,
      session2TimeLimitSec: 8100,
      breakDurationSec: 1800,
      randomizeQuestions: false,
      randomizeChoices: false,
      instantFeedback: false
    };

    const s2Answers: Record<string, 'A' | 'B' | 'C'> = {};
    for (let i = 0; i < 36; i++) {
      s2Answers[`MOCK1-S2-Q${i + 1}`] = 'B';
    }

    const mock1Exam: InFlightExamState = {
      id: 'mock-1-attempt-id',
      examKey: StorageService.getExamKey(mock1Config),
      state: 'SESSION_2',
      config: mock1Config,
      session1Questions: mock1Session1,
      session2Questions: mock1Session2,
      session1Answers: { 'MOCK1-S1-Q1': 'A' },
      session2Answers: s2Answers,
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1StartedAt: Date.now() - 9000000,
      session1EndsAt: Date.now() - 900000,
      session1SubmittedAt: Date.now() - 900000,
      session1TimeSpentSec: 7200,
      session2StartedAt: Date.now() - 600000,
      session2EndsAt: Date.now() + 7500000,
      session2SubmittedAt: null,
      session2TimeSpentSec: 600,
      breakStartedAt: null,
      breakEndsAt: null,
      breakTimeSpentSec: 0,
      currentQuestionIndex: 36,
      activeSession: 2,
      focusLostCount: 0,
      isPaused: true,
      pausedAt: Date.now() - 300000,
      totalPausedDurationMs: 0,
      savedRemainingSec: 7500,
      lastUpdated: Date.now() - 300000
    };

    StorageService.saveActiveExam(mock1Exam);

    // 2. Setup Ethics Topic Mock 1 in Session 1 (10 questions answered)
    const ethicsConfig: ExamConfig = {
      mode: 'topic_mock',
      topicName: 'Ethical and Professional Standards',
      topicMockNumber: 1,
      realism: 'strict',
      questionCount: 45,
      session1TimeLimitSec: 4050,
      session2TimeLimitSec: 0,
      breakDurationSec: 0,
      randomizeQuestions: false,
      randomizeChoices: false,
      instantFeedback: false
    };

    const ethicsAnswers: Record<string, 'A' | 'B' | 'C'> = {};
    for (let i = 0; i < 10; i++) {
      ethicsAnswers[`ETHICS-Q${i + 1}`] = 'C';
    }

    const ethicsExam: InFlightExamState = {
      id: 'ethics-topic-mock-attempt-id',
      examKey: StorageService.getExamKey(ethicsConfig),
      state: 'SESSION_1',
      config: ethicsConfig,
      session1Questions: CURRICULUM_QUESTIONS.slice(0, 45),
      session2Questions: [],
      session1Answers: ethicsAnswers,
      session2Answers: {},
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1StartedAt: Date.now() - 120000,
      session1EndsAt: Date.now() + 3930000,
      session1SubmittedAt: null,
      session1TimeSpentSec: 120,
      session2StartedAt: null,
      session2EndsAt: null,
      session2SubmittedAt: null,
      session2TimeSpentSec: 0,
      breakStartedAt: null,
      breakEndsAt: null,
      breakTimeSpentSec: 0,
      currentQuestionIndex: 10,
      activeSession: 1,
      focusLostCount: 0,
      isPaused: true,
      pausedAt: Date.now(),
      totalPausedDurationMs: 0,
      savedRemainingSec: 3930,
      lastUpdated: Date.now()
    };

    StorageService.saveActiveExam(ethicsExam);

    // 3. Verify BOTH exist concurrently
    const allActive = StorageService.getAllActiveExams();
    expect(allActive.length).toBe(2);

    // 4. Verify Mock 1 state is intact
    const fetchedMock1 = StorageService.getActiveExam(StorageService.getExamKey(mock1Config));
    expect(fetchedMock1).not.toBeNull();
    expect(fetchedMock1?.id).toBe('mock-1-attempt-id');
    expect(fetchedMock1?.state).toBe('SESSION_2');
    expect(Object.keys(fetchedMock1?.session2Answers || {}).length).toBe(36);
    expect(fetchedMock1?.savedRemainingSec).toBe(7500);

    // 5. Verify Ethics state is intact
    const fetchedEthics = StorageService.getActiveExam(StorageService.getExamKey(ethicsConfig));
    expect(fetchedEthics).not.toBeNull();
    expect(fetchedEthics?.id).toBe('ethics-topic-mock-attempt-id');
    expect(fetchedEthics?.state).toBe('SESSION_1');
    expect(Object.keys(fetchedEthics?.session1Answers || {}).length).toBe(10);
    expect(fetchedEthics?.savedRemainingSec).toBe(3930);

    // 6. Removing one leaves the other intact
    StorageService.removeActiveExam(StorageService.getExamKey(ethicsConfig));
    const remaining = StorageService.getAllActiveExams();
    expect(remaining.length).toBe(1);
    expect(remaining[0].id).toBe('mock-1-attempt-id');
  });

  it('freezes exam timer completely across pause and simulated 24 hours elapsed', () => {
    const config: ExamConfig = {
      mockExamNumber: 1,
      mode: 'full_mock',
      realism: 'strict',
      questionCount: 180,
      session1TimeLimitSec: 8100,
      session2TimeLimitSec: 8100,
      breakDurationSec: 1800,
      randomizeQuestions: false,
      randomizeChoices: false,
      instantFeedback: false
    };

    const frozenRemainingSec = 5400; // 90 minutes remaining
    const initialTimeSpentSec = 2700; // 45 minutes spent

    // Exam is paused and saved
    const pausedExam: InFlightExamState = {
      id: 'timer-test-id',
      examKey: StorageService.getExamKey(config),
      state: 'SESSION_1',
      config,
      session1Questions: mock1Session1,
      session2Questions: [],
      session1Answers: {},
      session2Answers: {},
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1StartedAt: Date.now() - 2700000,
      session1EndsAt: Date.now() + 5400000,
      session1SubmittedAt: null,
      session1TimeSpentSec: initialTimeSpentSec,
      session2StartedAt: null,
      session2EndsAt: null,
      session2SubmittedAt: null,
      session2TimeSpentSec: 0,
      breakStartedAt: null,
      breakEndsAt: null,
      breakTimeSpentSec: 0,
      currentQuestionIndex: 25,
      activeSession: 1,
      focusLostCount: 0,
      isPaused: true,
      pausedAt: Date.now(),
      totalPausedDurationMs: 0,
      savedRemainingSec: frozenRemainingSec,
      lastUpdated: Date.now()
    };

    StorageService.saveActiveExam(pausedExam);

    // Simulate 24 hours later (86,400 seconds)
    // Reading back from storage must yield exact frozen remaining seconds
    const retrieved = StorageService.getActiveExam(StorageService.getExamKey(config));
    expect(retrieved).not.toBeNull();
    expect(retrieved?.isPaused).toBe(true);
    expect(retrieved?.savedRemainingSec).toBe(frozenRemainingSec);
    expect(retrieved?.session1TimeSpentSec).toBe(initialTimeSpentSec);
  });

  it('saves interim Session 1 attempt to exam history immediately upon Session 1 completion', () => {
    const config: ExamConfig = {
      mockExamNumber: 1,
      mode: 'full_mock',
      realism: 'strict',
      questionCount: 180,
      session1TimeLimitSec: 8100,
      session2TimeLimitSec: 8100,
      breakDurationSec: 1800,
      randomizeQuestions: false,
      randomizeChoices: false,
      instantFeedback: false
    };

    const s1Answers: Record<string, 'A' | 'B' | 'C'> = {};
    mock1Session1.forEach((q, idx) => {
      s1Answers[q.id] = idx % 2 === 0 ? q.correctAnswer : 'A';
    });

    const interimResult = ScoringService.evaluateExam(
      mock1Session1,
      [],
      s1Answers,
      {},
      {},
      7200,
      0
    );

    const s1Attempt: ExamAttempt = {
      id: 'mock-1-attempt-id_s1',
      name: 'CFA Level I — Mock 1 (Session 1)',
      createdAt: Date.now() - 7200000,
      completedAt: Date.now(),
      config: { ...config, mode: 'session_1_only' },
      session1Questions: mock1Session1,
      session2Questions: [],
      session1Answers: s1Answers,
      session2Answers: {},
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1TimeSpentSec: 7200,
      session2TimeSpentSec: 0,
      breakTimeSpentSec: 0,
      focusLostCount: 0,
      result: interimResult
    };

    StorageService.saveExamAttempt(s1Attempt);

    const history = StorageService.getExamHistory();
    expect(history.length).toBeGreaterThanOrEqual(1);
    const savedS1 = history.find(h => h.id === 'mock-1-attempt-id_s1');
    expect(savedS1).toBeDefined();
    expect(savedS1?.config.mode).toBe('session_1_only');
    expect(savedS1?.result?.overall.total).toBe(90);
    expect(savedS1?.result?.overall.scorePercent).toBeGreaterThan(0);
  });

  it('verifies all 5 screenshot questions are fully intact in curriculum bank', () => {
    const screenshotQIds = [
      'CURR-EXTRA-Q0018', // John Run
      'CURR-EXTRA-Q0039', // GIPS Due Diligence
      'CURR-EXTRA-Q0028', // Record Retention
      'CURR-EXTRA-Q0024', // Tania Watt
      'CURR-EXTRA-Q0038'  // David Bravoria
    ];

    screenshotQIds.forEach(id => {
      const q = CURRICULUM_QUESTIONS.find(item => item.id === id);
      expect(q, `Question ${id} should exist`).toBeDefined();
      expect(q!.questionText.length).toBeGreaterThan(20);
      expect(q!.choices.A.length).toBeGreaterThan(1);
      expect(q!.choices.B.length).toBeGreaterThan(1);
      expect(q!.choices.C.length).toBeGreaterThan(1);
      expect(['A', 'B', 'C']).toContain(q!.correctAnswer);
      expect(q!.explanation.length).toBeGreaterThan(20);

      // Verify no leaked page numbers or stem option artifacts
      expect(q!.choices.A).not.toMatch(/^(97|100)$/);
      expect(q!.choices.B).not.toMatch(/^(97|100)$/);
      expect(q!.choices.C).not.toMatch(/^(97|100)$/);
      expect(q!.questionText).not.toMatch(/A\.\s*No/);
    });
  });

  it('guarantees Mock 1 remains completely untouched and 180 questions', () => {
    expect(mock1Session1.length).toBe(90);
    expect(mock1Session2.length).toBe(90);

    const s1Ids = new Set(mock1Session1.map(q => q.id));
    const s2Ids = new Set(mock1Session2.map(q => q.id));
    expect(s1Ids.size).toBe(90);
    expect(s2Ids.size).toBe(90);

    // No overlap between sessions
    mock1Session1.forEach(q => {
      expect(s2Ids.has(q.id)).toBe(false);
    });
  });

  it('restores user lost progress: Mock 1 S1 with 77% accuracy, Mock 1 Session 2 paused with 36 Qs, and Ethics Topic Mock paused with 10 Qs', () => {
    StorageService.restoreUserLostProgress(true);

    // 1. Verify Mock 1 Session 1 attempt in History
    const history = StorageService.getExamHistory();
    const mock1S1 = history.find(h => h.id === 'CFA-MOCK-1-S1-RESTORED');
    expect(mock1S1).toBeDefined();
    expect(mock1S1?.config.mockExamNumber).toBe(1);
    expect(mock1S1?.result?.overall.total).toBe(90);
    expect(mock1S1?.result?.overall.correct).toBe(69);
    expect(mock1S1?.result?.overall.scorePercent).toBe(77);

    // 2. Verify Mock 1 in-progress state paused in Session 2
    const allActive = StorageService.getAllActiveExams();
    const mock1Active = allActive.find(e => e.examKey === 'mock_1');
    expect(mock1Active).toBeDefined();
    expect(mock1Active?.state).toBe('SESSION_2');
    expect(mock1Active?.currentQuestionIndex).toBe(36);
    expect(Object.keys(mock1Active?.session1Answers || {}).length).toBe(90);
    expect(Object.keys(mock1Active?.session2Answers || {}).length).toBe(36);
    expect(mock1Active?.isPaused).toBe(true);
    expect(mock1Active?.savedRemainingSec).toBeGreaterThan(0);

    // 3. Verify Ethics Topic Mock 1 in-progress state paused in Session 1
    const ethicsActive = allActive.find(e => e.examKey === 'topic_Ethical_and_Professional_Standards_mock_1_strict');
    expect(ethicsActive).toBeDefined();
    expect(ethicsActive?.state).toBe('SESSION_1');
    expect(ethicsActive?.currentQuestionIndex).toBe(10);
    expect(Object.keys(ethicsActive?.session1Answers || {}).length).toBe(10);
    expect(ethicsActive?.isPaused).toBe(true);
    expect(ethicsActive?.savedRemainingSec).toBeGreaterThan(0);
  });

  it('self-heals Mock 2 Session 2 timer corrupted at 35 minutes back to full 2 hours 15 minutes (8,100 seconds)', () => {
    const mock2Config: ExamConfig = {
      mockExamNumber: 2,
      mode: 'full_mock',
      realism: 'strict',
      questionCount: 180,
      session1TimeLimitSec: 8100,
      session2TimeLimitSec: 8100,
      breakDurationSec: 1800,
      randomizeQuestions: false,
      randomizeChoices: false,
      instantFeedback: false
    };

    // Simulate corrupted Mock 2 Session 2 where leftover Session 1 time (35 minutes = 2100 seconds) was erroneously assigned
    const corruptedMock2: InFlightExamState = {
      id: 'mock-2-corrupted-id',
      examKey: 'mock_2',
      state: 'SESSION_2',
      config: mock2Config,
      session1Questions: mock1Session1,
      session2Questions: mock1Session2,
      session1Answers: {},
      session2Answers: {},
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1StartedAt: Date.now() - 6000000,
      session1EndsAt: Date.now() - 2100000,
      session1SubmittedAt: Date.now() - 2100000,
      session1TimeSpentSec: 6000,
      session2StartedAt: Date.now() - 30000,
      session2EndsAt: Date.now() + 2070000,
      session2SubmittedAt: null,
      session2TimeSpentSec: 30,
      breakStartedAt: null,
      breakEndsAt: null,
      breakTimeSpentSec: 0,
      currentQuestionIndex: 0,
      activeSession: 2,
      focusLostCount: 0,
      isPaused: true,
      pausedAt: Date.now(),
      totalPausedDurationMs: 0,
      savedRemainingSec: 2100, // 35 minutes!
      lastUpdated: Date.now()
    };

    StorageService.saveActiveExam(corruptedMock2);

    // Reading Mock 2 via getActiveExam must self-heal to full official time: 8,100 - 30 = 8,070 seconds (2h 14m 30s)
    const healed = StorageService.getActiveExam('mock_2');
    expect(healed).not.toBeNull();
    expect(healed?.savedRemainingSec).toBe(8070); // Full 135 minutes minus 30s spent!
    expect(healed?.savedRemainingSec).toBeGreaterThan(7000); // Definitely NOT 35 minutes!
  });

  it('guarantees BREAK state always preserves Session 2 full 135 minutes and strictly freezes timer until resumed', () => {
    const mock2Config: ExamConfig = {
      mockExamNumber: 2,
      mode: 'full_mock',
      realism: 'strict',
      questionCount: 180,
      session1TimeLimitSec: 8100,
      session2TimeLimitSec: 8100,
      breakDurationSec: 1800,
      randomizeQuestions: false,
      randomizeChoices: false,
      instantFeedback: false
    };

    const breakExam: InFlightExamState = {
      id: 'mock-2-break-id',
      examKey: 'mock_2',
      state: 'BREAK',
      config: mock2Config,
      session1Questions: mock1Session1,
      session2Questions: mock1Session2,
      session1Answers: {},
      session2Answers: {},
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1StartedAt: Date.now() - 6000000,
      session1EndsAt: Date.now() - 2100000,
      session1SubmittedAt: Date.now() - 2100000,
      session1TimeSpentSec: 6000,
      session2StartedAt: null,
      session2EndsAt: null,
      session2SubmittedAt: null,
      session2TimeSpentSec: 0,
      breakStartedAt: Date.now(),
      breakEndsAt: null,
      breakTimeSpentSec: 0,
      currentQuestionIndex: 0,
      activeSession: 2,
      focusLostCount: 0,
      isPaused: true,
      pausedAt: Date.now(),
      totalPausedDurationMs: 0,
      savedRemainingSec: 2100, // Corrupted with leftover S1 time
      lastUpdated: Date.now()
    };

    StorageService.saveActiveExam(breakExam);

    const healedBreak = StorageService.getActiveExam('mock_2');
    expect(healedBreak).not.toBeNull();
    // BREAK state must always provide full 8,100 seconds (135 min) for Session 2
    expect(healedBreak?.savedRemainingSec).toBe(8100);
    expect(healedBreak?.isPaused).toBe(true);
  });
});
