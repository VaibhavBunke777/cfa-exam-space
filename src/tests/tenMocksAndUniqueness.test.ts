import { describe, it, expect } from 'vitest';
import {
  MOCK_1_QUESTIONS,
  MOCK_2_QUESTIONS,
  MOCK_3_QUESTIONS,
  MOCK_4_QUESTIONS,
  MOCK_5_QUESTIONS,
  MOCK_6_QUESTIONS,
  MOCK_7_QUESTIONS,
  MOCK_8_QUESTIONS,
  MOCK_9_QUESTIONS,
  MOCK_10_QUESTIONS
} from '../data/seedQuestions';
import { Question } from '../types';

describe('10 Full Mocks Structure and Uniqueness Tests', () => {
  const allMocks: { id: number; questions: Question[] }[] = [
    { id: 1, questions: MOCK_1_QUESTIONS },
    { id: 2, questions: MOCK_2_QUESTIONS },
    { id: 3, questions: MOCK_3_QUESTIONS },
    { id: 4, questions: MOCK_4_QUESTIONS },
    { id: 5, questions: MOCK_5_QUESTIONS },
    { id: 6, questions: MOCK_6_QUESTIONS },
    { id: 7, questions: MOCK_7_QUESTIONS },
    { id: 8, questions: MOCK_8_QUESTIONS },
    { id: 9, questions: MOCK_9_QUESTIONS },
    { id: 10, questions: MOCK_10_QUESTIONS }
  ];

  it('verifies all 10 Full Mocks exist and each has exactly 180 questions', () => {
    expect(allMocks.length).toBe(10);
    for (const mock of allMocks) {
      expect(mock.questions.length).toBe(180);
    }
  });

  it('verifies each of the 10 Mocks has exactly 90 questions in Session 1 and 90 questions in Session 2', () => {
    for (const mock of allMocks) {
      const s1 = mock.questions.filter(q => q.session === 1);
      const s2 = mock.questions.filter(q => q.session === 2);
      expect(s1.length).toBe(90);
      expect(s2.length).toBe(90);
    }
  });

  it('verifies Mocks 6 through 10 strictly match the official 2026 CFA Level 1 topic blueprint', () => {
    const expectedS1Counts: Record<string, number> = {
      'Ethical and Professional Standards': 22,
      'Quantitative Methods': 22,
      'Economics': 14,
      'Financial Statement Analysis': 22,
      'Corporate Finance': 10
    };

    const expectedS2Counts: Record<string, number> = {
      'Equities': 22,
      'Fixed Income': 22,
      'Derivatives and Risk Management': 14,
      'Alternative Investments': 14,
      'Portfolio Construction': 18
    };

    for (const mock of allMocks.slice(5)) { // Mocks 6-10
      const s1 = mock.questions.filter(q => q.session === 1);
      const s2 = mock.questions.filter(q => q.session === 2);

      for (const [topic, count] of Object.entries(expectedS1Counts)) {
        const topicQs = s1.filter(q => q.topic === topic);
        expect(topicQs.length, `Mock ${mock.id} Session 1 ${topic}`).toBe(count);
      }

      for (const [topic, count] of Object.entries(expectedS2Counts)) {
        const topicQs = s2.filter(q => q.topic === topic);
        expect(topicQs.length, `Mock ${mock.id} Session 2 ${topic}`).toBe(count);
      }
    }
  });

  it('verifies ZERO repeated questions across all 10 mocks (100% unique question stems)', () => {
    const seen = new Set<string>();
    const duplicates: { id: string; originalStem: string }[] = [];

    const normalize = (t: string) => t.trim().toLowerCase().replace(/\s+/g, ' ');

    for (const mock of allMocks) {
      for (const q of mock.questions) {
        const key = normalize(q.questionText);
        if (seen.has(key)) {
          duplicates.push({ id: q.id, originalStem: q.questionText });
        } else {
          seen.add(key);
        }
      }
    }

    expect(duplicates).toEqual([]);
    expect(seen.size).toBe(1800); // 10 mocks * 180 questions = 1800 unique questions
  });

  it('verifies every question across all 10 mocks has valid choices, answer, and explanation', () => {
    for (const mock of allMocks) {
      for (const q of mock.questions) {
        expect(['A', 'B', 'C']).toContain(q.correctAnswer);
        expect(q.choices.A.trim().length).toBeGreaterThan(0);
        expect(q.choices.B.trim().length).toBeGreaterThan(0);
        expect(q.choices.C.trim().length).toBeGreaterThan(0);
        expect(q.explanation.trim().length).toBeGreaterThan(15);
      }
    }
  });

  it('verifies ZERO contradictions between correctAnswer and explanation across all questions', () => {
    const allQuestions = allMocks.flatMap(m => m.questions);

    // Specifically test MOCK1-S1-Q024 from user screenshot issue
    const q024 = allQuestions.find(q => q.id === 'MOCK1-S1-Q024');
    expect(q024).toBeDefined();
    expect(q024!.correctAnswer).toBe('A');
    expect(q024!.explanation).toContain('A. Correct because Standard IV(A)');
    expect(q024!.explanation).toContain('B. Incorrect');
    expect(q024!.explanation).toContain('C. Incorrect');

    // General check: No question should have an explanation stating the correctAnswer is Incorrect
    for (const q of allQuestions) {
      const exp = q.explanation;
      const ans = q.correctAnswer;
      const pat = new RegExp(`(?:^|\\n|\\.\\s+)(?:Option\\s+)?${ans}[\\.\\s:]+(?:is\\s+)?Incorrect\\b`, 'i');
      expect(pat.test(exp), `Question ${q.id} explanation contradicts correctAnswer ${ans}`).toBe(false);
    }
  });
});

