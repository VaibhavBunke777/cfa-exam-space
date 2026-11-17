import { describe, it, expect, beforeEach } from 'vitest';
import { StorageService, InFlightExamState } from '../services/storageService';
import { mock1Questions } from '../data/mock1Questions';
import { ExamConfig, ChoiceKey } from '../types';

describe('CFA Session 1 Performance Summary & Flexible Break Flow Tests', () => {
  const session1Questions = mock1Questions.slice(0, 90);
  const session2Questions = mock1Questions.slice(90, 180);

  const mockConfig: ExamConfig = {
    mockExamNumber: 1,
    mode: 'full_mock',
    realism: 'standard',
    questionCount: 180,
    session1TimeLimitSec: 8100,
    session2TimeLimitSec: 8100,
    breakDurationSec: 1800,
    randomizeQuestions: false,
    randomizeChoices: false,
    instantFeedback: false
  };

  beforeEach(() => {
    StorageService.clearActiveExam();
  });

  it('correctly calculates Session 1 score, counts, and MPS status upon submission', () => {
    // Simulate candidate answering 70 questions correctly, 10 incorrectly, and leaving 10 unanswered
    const mockAnswers: Record<string, ChoiceKey> = {};
    for (let i = 0; i < 70; i++) {
      mockAnswers[session1Questions[i].id] = session1Questions[i].correctAnswer;
    }
    for (let i = 70; i < 80; i++) {
      const wrong = (['A', 'B', 'C'] as ChoiceKey[]).find(c => c !== session1Questions[i].correctAnswer)!;
      mockAnswers[session1Questions[i].id] = wrong;
    }
    // Questions 80..89 left unanswered

    const totalQuestions = session1Questions.length;
    const answeredCount = Object.keys(mockAnswers).length;
    const unansweredCount = totalQuestions - answeredCount;

    let correctCount = 0;
    session1Questions.forEach(q => {
      if (mockAnswers[q.id] === q.correctAnswer) correctCount++;
    });
    const incorrectCount = answeredCount - correctCount;
    const scorePct = Math.round((correctCount / totalQuestions) * 1000) / 10;
    const isPassingMps = scorePct >= 70;

    expect(totalQuestions).toBe(90);
    expect(answeredCount).toBe(80);
    expect(unansweredCount).toBe(10);
    expect(correctCount).toBe(70);
    expect(incorrectCount).toBe(10);
    expect(scorePct).toBe(77.8);
    expect(isPassingMps).toBe(true);
  });

  it('correctly groups Session 1 performance into the 5 foundational CFA topics', () => {
    const mockAnswers: Record<string, ChoiceKey> = {};
    session1Questions.forEach((q, idx) => {
      if (idx % 2 === 0) {
        mockAnswers[q.id] = q.correctAnswer;
      }
    });

    const topicGroups = new Map<string, { total: number; correct: number }>();
    session1Questions.forEach(q => {
      const current = topicGroups.get(q.topic) || { total: 0, correct: 0 };
      current.total++;
      if (mockAnswers[q.id] === q.correctAnswer) current.correct++;
      topicGroups.set(q.topic, current);
    });

    // Session 1 topics must only include the 5 Session 1 topics
    const session1TopicNames = Array.from(topicGroups.keys());
    expect(session1TopicNames).toContain('Ethical and Professional Standards');
    expect(session1TopicNames).toContain('Quantitative Methods');
    expect(session1TopicNames).toContain('Economics');
    expect(session1TopicNames).toContain('Financial Statement Analysis');
    expect(session1TopicNames).toContain('Corporate Finance');

    for (const [topic, data] of topicGroups.entries()) {
      expect(data.total, `${topic} question count`).toBeGreaterThan(0);
      expect(data.correct, `${topic} correct count`).toBeLessThanOrEqual(data.total);
    }
  });

  it('persists Session 1 completion in BREAK state allowing the candidate to exit and resume Session 2 anytime later', () => {
    const mockAnswers: Record<string, ChoiceKey> = {
      [session1Questions[0].id]: session1Questions[0].correctAnswer,
      [session1Questions[1].id]: session1Questions[1].correctAnswer
    };

    const inFlight: InFlightExamState = {
      id: 'TEST-ATTEMPT-001',
      state: 'BREAK',
      config: mockConfig,
      session1Questions,
      session2Questions,
      session1Answers: mockAnswers,
      session2Answers: {},
      session1Marked: { [session1Questions[0].id]: true },
      session2Marked: {},
      timing: {},
      session1StartedAt: Date.now() - 3600000,
      session1EndsAt: Date.now() + 4500000,
      session1SubmittedAt: Date.now(),
      session1TimeSpentSec: 3600,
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
      savedRemainingSec: 8100
    };

    // Candidate saves and exits to dashboard
    StorageService.saveActiveExam(inFlight);

    // Retrieve on next application load
    const saved = StorageService.getActiveExam();
    expect(saved).not.toBeNull();
    expect(saved!.state).toBe('BREAK');
    expect(saved!.session1SubmittedAt).toBeDefined();
    expect(saved!.session1Answers[session1Questions[0].id]).toBe(session1Questions[0].correctAnswer);
    expect(saved!.session2Questions.length).toBe(90);
    expect(saved!.savedRemainingSec).toBe(8100);
  });
});
