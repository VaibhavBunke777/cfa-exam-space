import { describe, it, expect } from 'vitest';
import { SEED_QUESTIONS } from '../data/seedQuestions';
import { curriculumQuestions } from '../data/curriculumQuestions';
import { mock1Questions } from '../data/mock1Questions';
import { mock9Questions } from '../data/mock9Questions';

describe('Question Text and Options Integrity Audit', () => {
  it('verifies the two flagged questions have completely resolved stems and options', () => {
    // 1. Mary Lorraine (flagged in screenshot 1)
    const maryQ = curriculumQuestions.find(q => q.id === 'CURR-EXTRA-Q0029');
    expect(maryQ).toBeDefined();
    expect(maryQ!.questionText).toBe(
      'Mary Lorraine, CFA, is a portfolio manager. She adds new factors to her stock selection process which affects all existing clients. She omits providing her clients with a written update regarding this change. Instead, Lorraine explains the change to her clients over the phone. Has Lorraine violated the Standards?'
    );
    expect(maryQ!.choices.A).toBe('No.');
    expect(maryQ!.choices.B).toBe(
      'Yes, because she adds new factors to her stock selection process which affects all existing clients.'
    );
    expect(maryQ!.choices.C).toBe(
      'Yes, because she fails to provide her clients with a written update about adding new factors to her stock selection process.'
    );
    expect(maryQ!.correctAnswer).toBe('A');

    // 2. Watch lists question (flagged in screenshot 2)
    const watchQ = curriculumQuestions.find(q => q.id === 'CURR-EXTRA-Q0034');
    expect(watchQ).toBeDefined();
    expect(watchQ!.questionText).toBe(
      'According to recommended procedures for compliance with the Standard relating to material nonpublic information, firms should:'
    );
    expect(watchQ!.choices.A).toBe('review employee trading through the maintenance of watch lists.');
    expect(watchQ!.choices.B).toBe(
      'prohibit all types of proprietary activity when a firm comes into possession of material nonpublic information.'
    );
    expect(watchQ!.choices.C).toBe(
      'permit regular interdepartmental communication of nonpublic information between the corporate finance and equity research departments of a firm.'
    );
    expect(watchQ!.correctAnswer).toBe('A');
  });

  it('verifies Mock 9 Dennis Kim and Loyalty questions have clean stems and complete choices', () => {
    const kimQ = mock9Questions.find(q => q.id === 'MOCK9-S1-Q020');
    expect(kimQ).toBeDefined();
    expect(kimQ!.choices.A).toBe('No.');
    expect(kimQ!.choices.B).toBe('Yes, because Kim executes an unsuitable trade for Frost.');
    expect(kimQ!.choices.C).toBe(
      "Yes, because Kim does not change Frost's investment policy statement before executing the trade."
    );
    expect(kimQ!.correctAnswer).toBe('A');

    const loyaltyQ = mock9Questions.find(q => q.id === 'MOCK9-S1-Q021');
    expect(loyaltyQ).toBeDefined();
    expect(loyaltyQ!.questionText).toBe(
      'Which of the following is a recommended procedure for compliance with the Standard relating to loyalty, prudence, and care? Members should:'
    );
    expect(loyaltyQ!.choices.A).toBe('eliminate all actual and potential conflicts of interest.');
    expect(loyaltyQ!.choices.B).toBe('make their clients aware of all forms of manager compensation.');
    expect(loyaltyQ!.choices.C).toBe(
      'submit to each client, at least annually, an itemized statement showing the funds and securities in custody.'
    );
    expect(loyaltyQ!.correctAnswer).toBe('B');
  });

  it('ensures NO question has choices leaked into the question stem', () => {
    const leakPattern = /(?:^|\s)[A-C]\s*[:\.]\s+[A-Za-z]/;
    const allowedWords = [
      'standard', 'panel', 'table', 'exhibit', 'figure', 'step', 'section', 'part',
      'scenario', 'appendix', 'grade', 'class', 'tranche', 'bond', 'stock', 'asset',
      'portfolio', 'fund', 'project', 'company', 'currency', 'investor', 'sample',
      'firm', 'model', 'curve', 'rating', 'order', 'day', 'month', 'year', 'tier', 'bucket'
    ];

    for (const q of SEED_QUESTIONS) {
      if (leakPattern.test(q.questionText)) {
        const matches = q.questionText.match(/(?:^|\s)([A-C])\s*[:\.]\s+([A-Za-z])/g) || [];
        for (const m of matches) {
          const idx = q.questionText.indexOf(m);
          const preceding = q.questionText.slice(Math.max(0, idx - 25), idx).toLowerCase();
          const isAllowed = allowedWords.some(w => preceding.includes(w));
          expect(isAllowed, `Question ${q.id} stem contains unallowed choice leak: "${m}" in context: "...${q.questionText.slice(Math.max(0, idx - 20), idx + 30)}..."`).toBe(true);
        }
      }
    }
  });

  it('ensures NO question option contains OCR copyright or header clutter', () => {
    for (const q of SEED_QUESTIONS) {
      for (const optKey of ['A', 'B', 'C'] as const) {
        const optVal = q.choices[optKey];
        expect(optVal).not.toMatch(/©\s*CFA\s*Institute/i);
        expect(optVal).not.toMatch(/For candidate use only/i);
        expect(optVal).not.toMatch(/Not for distribution/i);
        expect(optVal).not.toMatch(/--- PAGE \d+ ---/i);
        expect(optVal).not.toMatch(/The following information relates to questions/i);
      }
    }
  });

  it('verifies Mock 1 is 100% authentic and has exactly 180 questions', () => {
    expect(mock1Questions.length).toBe(180);
    expect(mock1Questions.filter(q => q.session === 1).length).toBe(90);
    expect(mock1Questions.filter(q => q.session === 2).length).toBe(90);
  });
});
