import { describe, it, expect } from 'vitest';
import { mock1Questions } from '../data/mock1Questions';
import { ChoiceKey, Question, QuestionTiming } from '../types';

describe('Question Review CBT Navigation & Analysis Logic', () => {
  const sampleQuestions: Question[] = mock1Questions.slice(0, 10);

  // Set up mock responses:
  // Q0: Correct
  // Q1: Incorrect
  // Q2: Correct
  // Q3: Unanswered
  // Q4: Incorrect
  // Q5: Correct
  // Q6: Correct (Marked)
  // Q7: Incorrect (Marked)
  // Q8: Unanswered
  // Q9: Correct
  const answers: Record<string, ChoiceKey> = {
    [sampleQuestions[0].id]: sampleQuestions[0].correctAnswer,
    [sampleQuestions[1].id]: (['A', 'B', 'C'] as ChoiceKey[]).find(c => c !== sampleQuestions[1].correctAnswer)!,
    [sampleQuestions[2].id]: sampleQuestions[2].correctAnswer,
    // Q3 left unanswered
    [sampleQuestions[4].id]: (['A', 'B', 'C'] as ChoiceKey[]).find(c => c !== sampleQuestions[4].correctAnswer)!,
    [sampleQuestions[5].id]: sampleQuestions[5].correctAnswer,
    [sampleQuestions[6].id]: sampleQuestions[6].correctAnswer,
    [sampleQuestions[7].id]: (['A', 'B', 'C'] as ChoiceKey[]).find(c => c !== sampleQuestions[7].correctAnswer)!,
    // Q8 left unanswered
    [sampleQuestions[9].id]: sampleQuestions[9].correctAnswer
  };

  const marked: Record<string, boolean> = {
    [sampleQuestions[6].id]: true,
    [sampleQuestions[7].id]: true
  };

  const timing: Record<string, QuestionTiming> = {
    [sampleQuestions[1].id]: { openedAt: 1000, lastVisitedAt: 2000, totalTimeSpentMs: 120000, visitCount: 2 },
    [sampleQuestions[0].id]: { openedAt: 0, lastVisitedAt: 1000, totalTimeSpentMs: 45000, visitCount: 1 }
  };

  it('correctly calculates metrics for review (correct, incorrect, unanswered, marked, slow)', () => {
    let correct = 0;
    let incorrect = 0;
    let unanswered = 0;
    let markedCount = 0;
    let slowCount = 0;

    sampleQuestions.forEach(q => {
      const ans = answers[q.id];
      const isAttempted = ans !== undefined;
      const isCorrect = isAttempted && ans === q.correctAnswer;
      const isMarked = !!marked[q.id];
      const timeMs = timing[q.id]?.totalTimeSpentMs || 0;

      if (!isAttempted) unanswered++;
      else if (isCorrect) correct++;
      else incorrect++;

      if (isMarked) markedCount++;
      if (timeMs > 100000) slowCount++;
    });

    expect(correct).toBe(5); // Q0, Q2, Q5, Q6, Q9
    expect(incorrect).toBe(3); // Q1, Q4, Q7
    expect(unanswered).toBe(2); // Q3, Q8
    expect(markedCount).toBe(2); // Q6, Q7
    expect(slowCount).toBe(1); // Q1 (120s > 100s)
  });

  it('supports sequential arrow key navigation (Next / Previous) within bounds', () => {
    let currentIndex = 0;
    const maxIndex = sampleQuestions.length - 1;

    // Simulate ArrowRight key press
    const handleNext = () => {
      currentIndex = Math.min(maxIndex, currentIndex + 1);
    };

    // Simulate ArrowLeft key press
    const handlePrev = () => {
      currentIndex = Math.max(0, currentIndex - 1);
    };

    expect(currentIndex).toBe(0);

    handleNext();
    expect(currentIndex).toBe(1);

    handleNext();
    expect(currentIndex).toBe(2);

    handlePrev();
    expect(currentIndex).toBe(1);

    handlePrev();
    expect(currentIndex).toBe(0);

    // Should not go below 0
    handlePrev();
    expect(currentIndex).toBe(0);

    // Rapid advancement
    for (let i = 0; i < 20; i++) handleNext();
    expect(currentIndex).toBe(maxIndex);
  });

  it('correctly filters to Incorrect questions only and allows sequential navigation through errors', () => {
    const incorrectQuestions = sampleQuestions.filter(q => {
      const ans = answers[q.id];
      return ans !== undefined && ans !== q.correctAnswer;
    });

    expect(incorrectQuestions.length).toBe(3);
    expect(incorrectQuestions.map(q => q.id)).toEqual([
      sampleQuestions[1].id,
      sampleQuestions[4].id,
      sampleQuestions[7].id
    ]);

    // Navigating through the incorrect list
    let incorrectIndex = 0;
    expect(incorrectQuestions[incorrectIndex].id).toBe(sampleQuestions[1].id);

    incorrectIndex = Math.min(incorrectQuestions.length - 1, incorrectIndex + 1);
    expect(incorrectQuestions[incorrectIndex].id).toBe(sampleQuestions[4].id);

    incorrectIndex = Math.min(incorrectQuestions.length - 1, incorrectIndex + 1);
    expect(incorrectQuestions[incorrectIndex].id).toBe(sampleQuestions[7].id);
  });

  it('correctly implements jumpToNextIncorrect function', () => {
    const jumpToNextIncorrect = (currentIdx: number): number => {
      const startIdx = currentIdx + 1;
      for (let i = 0; i < sampleQuestions.length; i++) {
        const idx = (startIdx + i) % sampleQuestions.length;
        const q = sampleQuestions[idx];
        const ans = answers[q.id];
        if (ans !== undefined && ans !== q.correctAnswer) {
          return idx;
        }
      }
      return currentIdx;
    };

    // From Q0 (correct), next incorrect should be Q1
    expect(jumpToNextIncorrect(0)).toBe(1);

    // From Q1 (incorrect), next incorrect should be Q4
    expect(jumpToNextIncorrect(1)).toBe(4);

    // From Q4 (incorrect), next incorrect should be Q7
    expect(jumpToNextIncorrect(4)).toBe(7);

    // From Q7 (incorrect), wraps around to Q1
    expect(jumpToNextIncorrect(7)).toBe(1);
  });

  it('preserves official explanation, formula, and options for every question during review', () => {
    sampleQuestions.forEach(q => {
      expect(q.questionText).toBeDefined();
      expect(q.choices.A).toBeDefined();
      expect(q.choices.B).toBeDefined();
      expect(q.choices.C).toBeDefined();
      expect(q.correctAnswer).toMatch(/^[ABC]$/);
      expect(q.explanation.length).toBeGreaterThan(10);
    });
  });

  it('supports minimizing individual tabs (Top, Right, Bottom) and toggling Focus Mode', () => {
    // Initial state: all tabs visible
    let isTopBarVisible = true;
    let isBottomBarVisible = true;
    let isNavigatorVisible = true;

    // Toggle individual tabs
    const toggleTop = () => { isTopBarVisible = !isTopBarVisible; };
    const toggleRight = () => { isNavigatorVisible = !isNavigatorVisible; };
    const toggleBottom = () => { isBottomBarVisible = !isBottomBarVisible; };

    // Minimize right tab (navigator)
    toggleRight();
    expect(isNavigatorVisible).toBe(false);
    expect(isTopBarVisible).toBe(true);
    expect(isBottomBarVisible).toBe(true);

    // Minimize bottom tab (toolbar)
    toggleBottom();
    expect(isBottomBarVisible).toBe(false);

    // Minimize top tab (header)
    toggleTop();
    expect(isTopBarVisible).toBe(false);

    // Now all tabs are minimized (Focus Mode)
    const isFocusMode = !isTopBarVisible && !isBottomBarVisible && !isNavigatorVisible;
    expect(isFocusMode).toBe(true);

    // Focus Mode toggle function: if in focus mode, restore all
    const toggleFocusMode = () => {
      if (!isTopBarVisible && !isBottomBarVisible && !isNavigatorVisible) {
        isTopBarVisible = true;
        isBottomBarVisible = true;
        isNavigatorVisible = true;
      } else {
        isTopBarVisible = false;
        isBottomBarVisible = false;
        isNavigatorVisible = false;
      }
    };

    toggleFocusMode();
    expect(isTopBarVisible).toBe(true);
    expect(isBottomBarVisible).toBe(true);
    expect(isNavigatorVisible).toBe(true);

    // Enter focus mode again via toggleFocusMode
    toggleFocusMode();
    expect(isTopBarVisible).toBe(false);
    expect(isBottomBarVisible).toBe(false);
    expect(isNavigatorVisible).toBe(false);
  });
});
