import { describe, it, expect } from 'vitest';
import { SEED_QUESTIONS } from '../data/seedQuestions';
import { RandomizationService } from '../services/randomizationService';
import { ScoringService } from '../services/scoringService';
import { ExamConfig, ChoiceKey } from '../types';

describe('RandomizationService', () => {
  it('generates a full 180-question mock with 90 questions in Session 1 and 90 in Session 2', () => {
    const config: ExamConfig = {
      mode: 'full_mock',
      realism: 'strict',
      questionCount: 180,
      session1TimeLimitSec: 8100,
      session2TimeLimitSec: 8100,
      breakDurationSec: 1800,
      randomizeQuestions: true,
      randomizeChoices: true,
      instantFeedback: false
    };

    const exam = RandomizationService.buildExamQuestions(SEED_QUESTIONS, config);
    expect(exam.session1.length).toBe(90);
    expect(exam.session2.length).toBe(90);

    // Verify all Session 1 questions belong to session 1
    exam.session1.forEach(q => {
      expect(q.session).toBe(1);
    });

    // Verify all Session 2 questions belong to session 2
    exam.session2.forEach(q => {
      expect(q.session).toBe(2);
    });

    // Verify no duplicates across exam
    const allIds = [...exam.session1.map(q => q.id), ...exam.session2.map(q => q.id)];
    const uniqueIds = new Set(allIds);
    expect(uniqueIds.size).toBe(180);
  });

  it('preserves correct answer text when randomizing choices in practice mode', () => {
    const original = SEED_QUESTIONS[0];
    const originalCorrectText = original.choices[original.correctAnswer];

    const randomized = RandomizationService.randomizeQuestionChoices(original);
    const newCorrectText = randomized.choices[randomized.correctAnswer];

    expect(newCorrectText).toBe(originalCorrectText);
  });

  it('preserves authentic CFA choices without shuffling for full mock exams', () => {
    const config: ExamConfig = {
      mockExamNumber: 1,
      mode: 'full_mock',
      realism: 'strict',
      questionCount: 180,
      session1TimeLimitSec: 8100,
      session2TimeLimitSec: 8100,
      breakDurationSec: 1800,
      randomizeQuestions: false,
      randomizeChoices: true, // Should be ignored for official mock exams
      instantFeedback: false
    };

    const exam = RandomizationService.buildExamQuestions(SEED_QUESTIONS, config);
    // Question 1 in Session 1 should have exact same choices as seed question
    const originalQ1 = SEED_QUESTIONS.find(q => q.id === exam.session1[0].id)!;
    expect(exam.session1[0].choices).toEqual(originalQ1.choices);
    expect(exam.session1[0].correctAnswer).toBe(originalQ1.correctAnswer);
  });

  it('ensures hydrating stored questions preserves choices and never causes option shifting or accuracy drop', async () => {
    const { StorageService } = await import('../services/storageService');
    const original = SEED_QUESTIONS[0];
    // Create an exam question with frozen choices
    const examQuestion = { ...original };
    const userChoiceKey = examQuestion.correctAnswer;

    // Simulate saving and then hydrating when opening the space again
    const hydratedQuestions = StorageService.hydrateStoredQuestions([examQuestion]);

    // The choices and correctAnswer must remain identical
    expect(hydratedQuestions[0].choices).toEqual(examQuestion.choices);
    expect(hydratedQuestions[0].correctAnswer).toBe(examQuestion.correctAnswer);

    // The user's answer still matches the correct answer
    expect(userChoiceKey).toBe(hydratedQuestions[0].correctAnswer);
  });
});

describe('ScoringService', () => {
  it('correctly scores an exam and assigns proper classifications', () => {
    const s1 = SEED_QUESTIONS.slice(0, 10);
    const s2 = SEED_QUESTIONS.slice(90, 100);

    const s1Answers: Record<string, ChoiceKey> = {};
    const s2Answers: Record<string, ChoiceKey> = {};

    // 8 correct in s1, 2 incorrect
    s1.forEach((q, idx) => {
      s1Answers[q.id] = idx < 8 ? q.correctAnswer : ((q.correctAnswer === 'A' ? 'B' : 'A') as ChoiceKey);
    });

    // 7 correct in s2, 3 unanswered
    s2.forEach((q, idx) => {
      if (idx < 7) {
        s2Answers[q.id] = q.correctAnswer;
      }
    });

    const result = ScoringService.evaluateExam(
      s1,
      s2,
      s1Answers,
      s2Answers,
      {},
      600,
      500
    );

    expect(result.overall.total).toBe(20);
    expect(result.overall.correct).toBe(15); // 8 + 7 = 15
    expect(result.overall.scorePercent).toBe(75);
    expect(result.overall.classification).toBe('Strong');
    expect(result.overall.unanswered).toBe(3);
    expect(result.overall.attempted).toBe(17);
  });
});
