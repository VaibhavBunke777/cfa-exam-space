import { describe, it, expect, beforeEach } from 'vitest';
import { StorageService, InFlightExamState } from '../services/storageService';
import { ScoringService } from '../services/scoringService';
import { mock1Questions } from '../data/mock1Questions';
import { ExamAttempt, ExamConfig, ChoiceKey } from '../types';

describe('Collective Dual-Session Analysis & Mock Tile Workflow Tests', () => {
  const session1Questions = mock1Questions.slice(0, 90);
  const session2Questions = mock1Questions.slice(90, 180);

  beforeEach(() => {
    StorageService.clearActiveExam();
    StorageService.clearExamHistory();
  });

  it('correctly evaluates full mock attempt with collective dual-session metrics', () => {
    // Session 1: 69/90 correct (77% accuracy)
    const s1Answers: Record<string, ChoiceKey> = {};
    for (let i = 0; i < 69; i++) {
      s1Answers[session1Questions[i].id] = session1Questions[i].correctAnswer;
    }
    for (let i = 69; i < 90; i++) {
      const wrong = (['A', 'B', 'C'] as ChoiceKey[]).find(c => c !== session1Questions[i].correctAnswer)!;
      s1Answers[session1Questions[i].id] = wrong;
    }

    // Session 2: 65/90 correct (72% accuracy)
    const s2Answers: Record<string, ChoiceKey> = {};
    for (let i = 0; i < 65; i++) {
      s2Answers[session2Questions[i].id] = session2Questions[i].correctAnswer;
    }
    for (let i = 65; i < 90; i++) {
      const wrong = (['A', 'B', 'C'] as ChoiceKey[]).find(c => c !== session2Questions[i].correctAnswer)!;
      s2Answers[session2Questions[i].id] = wrong;
    }

    const s1TimeSpent = 6300; // 105 min
    const s2TimeSpent = 6600; // 110 min

    const result = ScoringService.evaluateExam(
      session1Questions,
      session2Questions,
      s1Answers,
      s2Answers,
      {},
      s1TimeSpent,
      s2TimeSpent
    );

    // Verify Session 1 metrics
    expect(result.session1.total).toBe(90);
    expect(result.session1.correct).toBe(69);
    expect(result.session1.scorePercent).toBe(77);
    expect(result.session1.timeSpentSec).toBe(6300);

    // Verify Session 2 metrics
    expect(result.session2.total).toBe(90);
    expect(result.session2.correct).toBe(65);
    expect(result.session2.scorePercent).toBe(72);
    expect(result.session2.timeSpentSec).toBe(6600);

    // Verify Collective Overall Metrics (180 questions combined: 134/180 = 74%)
    expect(result.overall.total).toBe(180);
    expect(result.overall.correct).toBe(134);
    expect(result.overall.scorePercent).toBe(74);
    expect(result.overall.timeSpentSec).toBe(12900);
    expect(result.overall.classification).toBe('Strong');

    // Verify Session Delta calculation
    const delta = (result.session1.scorePercent - result.session2.scorePercent).toFixed(1);
    expect(delta).toBe('5.0'); // Session 1 was 5.0% higher (77 - 72)
  });

  it('verifies that Mock 1 Session 1 attempt allows launching Session 2 and finalizing full collective mock', () => {
    // Save Mock 1 Session 1 attempt to history
    const s1Answers: Record<string, ChoiceKey> = {};
    for (let i = 0; i < 69; i++) {
      s1Answers[session1Questions[i].id] = session1Questions[i].correctAnswer;
    }
    const interimResult = ScoringService.evaluateExam(
      session1Questions,
      [],
      s1Answers,
      {},
      {},
      5400,
      0
    );

    const s1Attempt: ExamAttempt = {
      id: 'mock_1_session_1_test',
      name: 'CFA Level I — Mock 1 (Session 1)',
      createdAt: Date.now() - 100000,
      completedAt: Date.now() - 50000,
      config: {
        mockExamNumber: 1,
        mode: 'session_1_only',
        realism: 'strict',
        questionCount: 90,
        session1TimeLimitSec: 8100,
        session2TimeLimitSec: 0,
        breakDurationSec: 1800,
        randomizeQuestions: false,
        randomizeChoices: false,
        instantFeedback: false
      },
      session1Questions,
      session2Questions: [],
      session1Answers: s1Answers,
      session2Answers: {},
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1TimeSpentSec: 5400,
      session2TimeSpentSec: 0,
      breakTimeSpentSec: 0,
      focusLostCount: 0,
      result: interimResult
    };

    StorageService.saveExamAttempt(s1Attempt);

    // Verify stored history has this attempt
    const history = StorageService.getExamHistory();
    expect(history.length).toBe(1);
    expect(history[0].config.mockExamNumber).toBe(1);
    expect(history[0].result.overall.scorePercent).toBe(77);

    // Now simulate candidate launching Session 2 from this attempt
    const matched = history.find(att => att.config.mockExamNumber === 1);
    expect(matched).toBeDefined();

    // Prepare full config and Session 2 questions
    const fullConfig: ExamConfig = {
      ...matched!.config,
      mode: 'full_mock',
      questionCount: 180,
      session2TimeLimitSec: 8100
    };

    const s2Qs = session2Questions;
    const s2Answers: Record<string, ChoiceKey> = {};
    for (let i = 0; i < 70; i++) {
      s2Answers[s2Qs[i].id] = s2Qs[i].correctAnswer;
    }

    // Evaluate collective result combining Session 1 and Session 2
    const collectiveResult = ScoringService.evaluateExam(
      matched!.session1Questions,
      s2Qs,
      matched!.session1Answers,
      s2Answers,
      {},
      matched!.session1TimeSpentSec,
      5000
    );

    const collectiveAttempt: ExamAttempt = {
      id: 'mock_1_collective_full',
      name: 'CFA Level I — Mock 1 (Full CBT)',
      createdAt: matched!.createdAt,
      completedAt: Date.now(),
      config: fullConfig,
      session1Questions: matched!.session1Questions,
      session2Questions: s2Qs,
      session1Answers: matched!.session1Answers,
      session2Answers: s2Answers,
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1TimeSpentSec: matched!.session1TimeSpentSec,
      session2TimeSpentSec: 5000,
      breakTimeSpentSec: 0,
      focusLostCount: 0,
      result: collectiveResult
    };

    StorageService.saveExamAttempt(collectiveAttempt);

    const updatedHistory = StorageService.getExamHistory();
    expect(updatedHistory.length).toBe(2);

    const fullMock = updatedHistory.find(h => h.config.mode === 'full_mock');
    expect(fullMock).toBeDefined();
    expect(fullMock!.session1Questions.length).toBe(90);
    expect(fullMock!.session2Questions.length).toBe(90);
    expect(fullMock!.result.session1.correct).toBe(69);
    expect(fullMock!.result.session2.correct).toBe(70);
    expect(fullMock!.result.overall.correct).toBe(139);
    expect(fullMock!.result.overall.total).toBe(180);
    expect(fullMock!.result.overall.scorePercent).toBe(77);
  });

  it('ensures multi-exam active states allow separate tracking of mock 1 and other exams', () => {
    // 1. Mock 1 in Break waiting for Session 2
    const mock1Break: InFlightExamState = {
      id: 'CFA-MOCK1-ACTIVE',
      examKey: 'full_mock_mock1',
      state: 'BREAK',
      config: {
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
      },
      session1Questions,
      session2Questions,
      session1Answers: { [session1Questions[0].id]: 'A' },
      session2Answers: {},
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1StartedAt: Date.now() - 5000,
      session1EndsAt: Date.now(),
      session1SubmittedAt: Date.now(),
      session1TimeSpentSec: 5000,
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
      isPaused: false,
      pausedAt: null,
      totalPausedDurationMs: 0,
      savedRemainingSec: 8100,
      lastUpdated: Date.now()
    };
    StorageService.saveActiveExam(mock1Break);

    // 2. Ethics Topic Mock paused
    const ethicsMock: InFlightExamState = {
      id: 'CFA-ETHICS-ACTIVE',
      examKey: 'topic_mock_ethics_1',
      state: 'SESSION_1',
      config: {
        mode: 'topic_mock',
        topicName: 'Ethical and Professional Standards',
        topicMockNumber: 1,
        realism: 'strict',
        questionCount: 90,
        session1TimeLimitSec: 8100,
        session2TimeLimitSec: 0,
        breakDurationSec: 1800,
        randomizeQuestions: false,
        randomizeChoices: false,
        instantFeedback: false
      },
      session1Questions: session1Questions.slice(0, 90),
      session2Questions: [],
      session1Answers: {},
      session2Answers: {},
      session1Marked: {},
      session2Marked: {},
      timing: {},
      session1StartedAt: Date.now(),
      session1EndsAt: Date.now() + 8100000,
      session1SubmittedAt: null,
      session1TimeSpentSec: 600,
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
      savedRemainingSec: 7500,
      lastUpdated: Date.now()
    };
    StorageService.saveActiveExam(ethicsMock);

    // Verify both active exams exist independently
    const allActive = StorageService.getAllActiveExams();
    expect(allActive.length).toBe(2);

    const m1 = StorageService.getActiveExam('full_mock_mock1');
    expect(m1).toBeDefined();
    expect(m1!.state).toBe('BREAK');
    expect(m1!.activeSession).toBe(2);

    const eth = StorageService.getActiveExam('topic_mock_ethics_1');
    expect(eth).toBeDefined();
    expect(eth!.state).toBe('SESSION_1');
    expect(eth!.savedRemainingSec).toBe(7500);
  });
});
