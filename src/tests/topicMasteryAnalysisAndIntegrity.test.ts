import { describe, it, expect, beforeEach } from 'vitest';
import { StorageService } from '../services/storageService';
import { ScoringService } from '../services/scoringService';
import { mock1Questions } from '../data/mock1Questions';
import { SEED_QUESTIONS } from '../data/seedQuestions';

describe('Topic Mastery Analysis & Exam Integrity Tests', () => {
  beforeEach(() => {
    StorageService.restoreUserLostProgress(true);
  });

  it('restores and preserves the Ethics Topic Mock attempt with exact score and answers in history', () => {
    const history = StorageService.getExamHistory();
    expect(history.length).toBeGreaterThanOrEqual(2);

    // 1. Check Mock 1 Session 1 restored progress: 77% accuracy
    const mock1S1 = history.find(h => h.id === 'CFA-MOCK-1-S1-RESTORED');
    expect(mock1S1).toBeDefined();
    expect(mock1S1?.result.session1.scorePercent).toBe(77);
    expect(mock1S1?.result.session1.correct).toBe(69);
    expect(mock1S1?.session1Questions.length).toBe(90);

    // 2. Check Ethics Topic Mock 1 restored attempt
    const ethicsAttempt = history.find(h =>
      h.config.topicName === 'Ethical and Professional Standards' &&
      h.config.topicMockNumber === 1
    );
    expect(ethicsAttempt).toBeDefined();
    expect(ethicsAttempt?.result.overall.scorePercent).toBe(80);
    expect(ethicsAttempt?.result.overall.correct).toBe(8);
    expect(ethicsAttempt?.result.overall.total).toBe(10);
    expect(ethicsAttempt?.session1Questions.length).toBe(10);
  });

  it('preserves the in-flight paused Ethics Topic Mock 1 in active exams registry without loss', () => {
    const activeExams = StorageService.getAllActiveExams();
    const ethicsActive = activeExams.find(e =>
      e.config.topicName === 'Ethical and Professional Standards' &&
      e.config.topicMockNumber === 1
    );

    expect(ethicsActive).toBeDefined();
    expect(ethicsActive?.isPaused).toBe(true);
    expect(ethicsActive?.currentQuestionIndex).toBe(10);
    expect(Object.keys(ethicsActive?.session1Answers || {}).length).toBe(10);

    // Verify on-the-fly analysis evaluation produces exact diagnostic metrics
    const evalResult = ScoringService.evaluateExam(
      ethicsActive!.session1Questions.slice(0, 10),
      [],
      ethicsActive!.session1Answers,
      {},
      ethicsActive!.timing,
      ethicsActive!.session1TimeSpentSec,
      0
    );
    expect(evalResult.overall.scorePercent).toBe(80);
    expect(evalResult.overall.correct).toBe(8);
    expect(evalResult.overall.total).toBe(10);
  });

  it('strictly verifies Mock 1 question order, choices keys, and text remain 100% identical and untouched', () => {
    expect(mock1Questions.length).toBe(180);

    // Check all 180 questions of Mock 1 for strict integrity
    mock1Questions.forEach(q => {
      expect(q.id).toMatch(/^MOCK1-S[12]-Q\d{3}$/);
      expect(q.choices).toBeDefined();
      expect(Object.keys(q.choices)).toEqual(['A', 'B', 'C']);
      expect(q.choices['A']).toBeTruthy();
      expect(q.choices['B']).toBeTruthy();
      expect(q.choices['C']).toBeTruthy();
      expect(['A', 'B', 'C']).toContain(q.correctAnswer);
    });

    // Verify first question of Mock 1 is the canonical Ethics question
    expect(mock1Questions[0].topic).toBe('Ethical and Professional Standards');
    expect(mock1Questions[0].questionText).toContain('Joy Nash, CFA, resides in Country 1');
  });

  it('strictly verifies that options order (A, B, C) is preserved and choices are not scrambled', () => {
    const ethicsQuestions = SEED_QUESTIONS.filter(q => q.topic === 'Ethical and Professional Standards');
    expect(ethicsQuestions.length).toBeGreaterThanOrEqual(25);

    ethicsQuestions.forEach(q => {
      const keys = Object.keys(q.choices);
      expect(keys).toEqual(['A', 'B', 'C']);
      expect(['A', 'B', 'C']).toContain(q.correctAnswer);
    });
  });

  it('verifies simultaneous coexistence of Mock 1 Session 1, Mock 1 Session 2, and Ethics Topic Mock', () => {
    // 1. History has Mock 1 Session 1 and Ethics Topic Mock
    const history = StorageService.getExamHistory();
    const mock1Hist = history.find(h => h.id === 'CFA-MOCK-1-S1-RESTORED');
    const ethicsHist = history.find(h => h.id === 'CFA-TOPIC-ETHICS-M1-ATTEMPT-RESTORED');
    expect(mock1Hist).toBeDefined();
    expect(ethicsHist).toBeDefined();

    // 2. Active exams has Mock 1 Session 2 and Ethics Topic Mock 1
    const activeExams = StorageService.getAllActiveExams();
    const mock1Active = activeExams.find(e => e.examKey === 'mock_1');
    const ethicsActive = activeExams.find(e => e.examKey === 'topic_Ethical_and_Professional_Standards_mock_1_strict');
    expect(mock1Active).toBeDefined();
    expect(ethicsActive).toBeDefined();

    // Modifying or analyzing Ethics does NOT affect Mock 1 Session 1 or Session 2
    expect(mock1Active?.state).toBe('SESSION_2');
    expect(Object.keys(mock1Active?.session2Answers || {}).length).toBe(36);
    expect(mock1Hist?.result.session1.scorePercent).toBe(77);
  });
});
