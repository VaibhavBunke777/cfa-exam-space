import { describe, it, expect, beforeEach } from 'vitest';
import { QuestionService } from '../services/questionService';
import { RandomizationService } from '../services/randomizationService';
import { StorageService } from '../services/storageService';
import { CFATopic, QuestionDifficulty } from '../types';

describe('Rapid Practice & Learn Quiz Engine', () => {
  const allQuestions = QuestionService.getAllQuestions();

  beforeEach(() => {
    StorageService.clearQuestionHistory();
  });

  it('verifies the full question bank contains all 2,810 authentic questions', () => {
    expect(allQuestions.length).toBe(2810);
  });

  it('generates a random practice quiz of exact input size N', () => {
    const testCounts = [5, 10, 25, 50, 100];
    for (const count of testCounts) {
      const quiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
        questionCount: count
      });
      expect(quiz.length).toBe(count);

      // Ensure every question has valid fields and choices
      quiz.forEach(q => {
        expect(q.id).toBeDefined();
        expect(q.questionText).toBeTruthy();
        expect(q.choices.A).toBeTruthy();
        expect(q.choices.B).toBeTruthy();
        expect(q.choices.C).toBeTruthy();
        expect(['A', 'B', 'C']).toContain(q.correctAnswer);
        expect(q.explanation).toBeTruthy();
      });
    }
  });

  it('supports selecting up to the entire 2,810 question bank in a single quiz', () => {
    const fullQuiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
      questionCount: 3000 // Clamps to 2,810
    });
    expect(fullQuiz.length).toBe(2810);
  });

  it('strictly filters by topic when specified', () => {
    const topic: CFATopic = 'Financial Statement Analysis';
    const quiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
      questionCount: 30,
      topics: [topic]
    });
    expect(quiz.length).toBe(30);
    quiz.forEach(q => {
      expect(q.topic).toBe(topic);
    });
  });

  it('strictly filters by multiple topics when specified', () => {
    const topics: CFATopic[] = ['Ethical and Professional Standards', 'Fixed Income'];
    const quiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
      questionCount: 40,
      topics
    });
    expect(quiz.length).toBe(40);
    quiz.forEach(q => {
      expect(topics).toContain(q.topic);
    });
  });

  it('filters by difficulty level when specified', () => {
    const difficulties: QuestionDifficulty[] = ['Easy', 'Medium', 'Hard'];
    for (const diff of difficulties) {
      const quiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
        questionCount: 15,
        difficulty: diff
      });
      expect(quiz.length).toBe(15);
      quiz.forEach(q => {
        expect(q.difficulty).toBe(diff);
      });
    }
  });

  it('supports source filtering (Mocks only vs Curriculum only)', () => {
    // Mocks only
    const mockQuiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
      questionCount: 20,
      includeMocks: true,
      includeCurriculum: false
    });
    expect(mockQuiz.length).toBe(20);
    mockQuiz.forEach(q => {
      expect(q.id.startsWith('MOCK')).toBe(true);
    });

    // Curriculum only
    const currQuiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
      questionCount: 20,
      includeMocks: false,
      includeCurriculum: true
    });
    expect(currQuiz.length).toBe(20);
    currQuiz.forEach(q => {
      expect(q.id.startsWith('MOCK')).toBe(false);
    });
  });

  it('supports targeted retrying of missed/incorrect questions only', () => {
    const firstQuiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
      questionCount: 10
    });
    const missedIds = [firstQuiz[1].id, firstQuiz[4].id, firstQuiz[7].id];

    const retryQuiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
      questionCount: 3,
      specificQuestionIds: missedIds
    });

    expect(retryQuiz.length).toBe(3);
    const retryIds = new Set(retryQuiz.map(q => q.id));
    missedIds.forEach(id => {
      expect(retryIds.has(id)).toBe(true);
    });
  });

  it('preserves answer fidelity and explanation alignment under choice randomization', () => {
    const sample = allQuestions.slice(0, 10);
    sample.forEach(orig => {
      const randomized = RandomizationService.randomizeQuestionChoices(orig);
      // The text of the new correct choice must exactly match the text of the original correct choice
      const originalCorrectText = orig.choices[orig.correctAnswer];
      const randomizedCorrectText = randomized.choices[randomized.correctAnswer];
      expect(randomizedCorrectText).toBe(originalCorrectText);
    });
  });

  describe('Question History & Repeat Prevention Engine', () => {
    it('records question attempts with correct outcomes and timestamps', () => {
      const q1 = allQuestions[0];
      const q2 = allQuestions[1];

      // Record q1 correct
      StorageService.recordQuestionAttempt(q1.id, true, q1.correctAnswer, q1.topic, q1.difficulty);
      // Record q2 incorrect
      const wrongChoice = q2.correctAnswer === 'A' ? 'B' : 'A';
      StorageService.recordQuestionAttempt(q2.id, false, wrongChoice, q2.topic, q2.difficulty);

      const history = StorageService.getQuestionHistory();
      expect(history[q1.id]).toBeDefined();
      expect(history[q1.id].lastOutcome).toBe('CORRECT');
      expect(history[q1.id].timesCorrect).toBe(1);
      expect(history[q1.id].timesIncorrect).toBe(0);

      expect(history[q2.id]).toBeDefined();
      expect(history[q2.id].lastOutcome).toBe('INCORRECT');
      expect(history[q2.id].timesCorrect).toBe(0);
      expect(history[q2.id].timesIncorrect).toBe(1);
    });

    it('accurately calculates Question Bank Progress stats across all 2,810 questions', () => {
      // Initially, clean slate
      let stats = StorageService.getQuestionBankProgressStats();
      expect(stats.totalQuestions).toBe(2810);
      expect(stats.totalAttempted).toBe(0);
      expect(stats.totalUnattempted).toBe(2810);
      expect(stats.totalCorrect).toBe(0);
      expect(stats.totalIncorrect).toBe(0);

      // Record 10 attempts: 7 correct, 3 incorrect
      for (let i = 0; i < 7; i++) {
        const q = allQuestions[i];
        StorageService.recordQuestionAttempt(q.id, true, q.correctAnswer, q.topic, q.difficulty);
      }
      for (let i = 7; i < 10; i++) {
        const q = allQuestions[i];
        const wrongChoice = q.correctAnswer === 'A' ? 'B' : 'A';
        StorageService.recordQuestionAttempt(q.id, false, wrongChoice, q.topic, q.difficulty);
      }

      stats = StorageService.getQuestionBankProgressStats();
      expect(stats.totalQuestions).toBe(2810);
      expect(stats.totalAttempted).toBe(10);
      expect(stats.totalUnattempted).toBe(2800);
      expect(stats.totalCorrect).toBe(7);
      expect(stats.totalIncorrect).toBe(3);
      expect(stats.overallAccuracyPct).toBe(70);
    });

    it('strictly guarantees 0% repeats when poolFilter is UNATTEMPTED_ONLY', () => {
      // Simulate attempting 50 questions
      const attemptedSlice = allQuestions.slice(0, 50);
      attemptedSlice.forEach((q, idx) => {
        StorageService.recordQuestionAttempt(
          q.id,
          idx % 2 === 0,
          q.correctAnswer,
          q.topic,
          q.difficulty
        );
      });

      const history = StorageService.getQuestionHistory();
      const attemptedIds = new Set(Object.keys(history));
      expect(attemptedIds.size).toBe(50);

      // Generate a new 40-question quiz with UNATTEMPTED_ONLY
      const freshQuiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
        questionCount: 40,
        poolFilter: 'UNATTEMPTED_ONLY',
        questionHistory: history
      });

      expect(freshQuiz.length).toBe(40);
      // Guarantee 0% collision with any previously attempted question
      freshQuiz.forEach(q => {
        expect(attemptedIds.has(q.id)).toBe(false);
      });
    });

    it('strictly selects only incorrect questions when poolFilter is INCORRECT_ONLY', () => {
      // Mark 15 questions incorrect, 20 questions correct
      for (let i = 0; i < 20; i++) {
        const q = allQuestions[i];
        StorageService.recordQuestionAttempt(q.id, true, q.correctAnswer, q.topic, q.difficulty);
      }
      for (let i = 20; i < 35; i++) {
        const q = allQuestions[i];
        const wrong = q.correctAnswer === 'A' ? 'B' : 'A';
        StorageService.recordQuestionAttempt(q.id, false, wrong, q.topic, q.difficulty);
      }

      const history = StorageService.getQuestionHistory();
      const incorrectIds = new Set(
        Object.values(history)
          .filter(h => h.lastOutcome === 'INCORRECT')
          .map(h => h.questionId)
      );
      expect(incorrectIds.size).toBe(15);

      const retryQuiz = RandomizationService.buildPracticeQuizQuestions(allQuestions, {
        questionCount: 15,
        poolFilter: 'INCORRECT_ONLY',
        questionHistory: history
      });

      expect(retryQuiz.length).toBe(15);
      retryQuiz.forEach(q => {
        expect(incorrectIds.has(q.id)).toBe(true);
      });
    });

    it('allows resetting question history cleanly', () => {
      // Record some attempts
      allQuestions.slice(0, 5).forEach(q => {
        StorageService.recordQuestionAttempt(q.id, true, q.correctAnswer, q.topic, q.difficulty);
      });
      expect(StorageService.getQuestionBankProgressStats().totalAttempted).toBe(5);

      // Reset
      StorageService.clearQuestionHistory();
      const resetStats = StorageService.getQuestionBankProgressStats();
      expect(resetStats.totalAttempted).toBe(0);
      expect(resetStats.totalUnattempted).toBe(2810);
      expect(resetStats.totalCorrect).toBe(0);
      expect(resetStats.totalIncorrect).toBe(0);
    });

    it('maintains a distinct separation between Mock Exam attempts and Practice Quiz attempts', () => {
      const qMock1 = allQuestions[10];
      const qMock2 = allQuestions[11];
      const qQuiz1 = allQuestions[20];
      const qBoth = allQuestions[30];

      // 1. Record Mock Exam attempts
      StorageService.recordQuestionAttempt(qMock1.id, true, qMock1.correctAnswer, qMock1.topic, qMock1.difficulty, 'MOCK');
      const wrong = qMock2.correctAnswer === 'A' ? 'B' : 'A';
      StorageService.recordQuestionAttempt(qMock2.id, false, wrong, qMock2.topic, qMock2.difficulty, 'MOCK');

      // 2. Record Practice Quiz attempt
      StorageService.recordQuestionAttempt(qQuiz1.id, true, qQuiz1.correctAnswer, qQuiz1.topic, qQuiz1.difficulty, 'PRACTICE_QUIZ');

      // 3. Record attempt in both
      StorageService.recordQuestionAttempt(qBoth.id, true, qBoth.correctAnswer, qBoth.topic, qBoth.difficulty, 'MOCK');
      StorageService.recordQuestionAttempt(qBoth.id, false, wrong, qBoth.topic, qBoth.difficulty, 'PRACTICE_QUIZ');

      const stats = StorageService.getQuestionBankProgressStats();
      // Total distinct questions attempted = 4
      expect(stats.totalAttempted).toBe(4);

      // Mock specific stats: 3 questions attempted in mocks (qMock1, qMock2, qBoth)
      expect(stats.mockStats.attempted).toBe(3);
      expect(stats.mockStats.correct).toBe(2);
      expect(stats.mockStats.incorrect).toBe(1);
      expect(stats.mockStats.accuracyPct).toBe(67);

      // Quiz specific stats: 2 questions attempted in quiz (qQuiz1, qBoth)
      expect(stats.quizStats.attempted).toBe(2);
      expect(stats.quizStats.correct).toBe(1);
      expect(stats.quizStats.incorrect).toBe(1);
      expect(stats.quizStats.accuracyPct).toBe(50);

      // Overlap
      expect(stats.bothCount).toBe(1); // qBoth
      expect(stats.mockOnlyCount).toBe(2); // qMock1, qMock2
      expect(stats.quizOnlyCount).toBe(1); // qQuiz1
    });

    it('preserves canonical sequence for linear revision of attempted questions', () => {
      // Simulate attempting questions out of order
      const qIndices = [500, 20, 1500, 100, 2500];
      qIndices.forEach(idx => {
        const q = allQuestions[idx];
        StorageService.recordQuestionAttempt(q.id, true, q.correctAnswer, q.topic, q.difficulty);
      });

      const history = StorageService.getQuestionHistory();
      // Linear sequence should follow canonical master order (20, 100, 500, 1500, 2500)
      const linearAttempted = allQuestions.filter(q => !!history[q.id]);
      expect(linearAttempted.length).toBe(5);

      const linearIds = linearAttempted.map(q => q.id);
      expect(linearIds).toEqual([
        allQuestions[20].id,
        allQuestions[100].id,
        allQuestions[500].id,
        allQuestions[1500].id,
        allQuestions[2500].id
      ]);
    });
  });
});
