import {
  CFATopic,
  ChoiceKey,
  ExamConfig,
  OFFICIAL_2026_TOPIC_WEIGHTS,
  Question,
  QuestionAttemptRecord,
  QuestionDifficulty,
  QuestionPoolFilter,
  SESSION_1_TOPICS,
  SESSION_2_TOPICS
} from '../types';

export class RandomizationService {
  /**
   * Shuffles an array using Fisher-Yates algorithm
   */
  static shuffleArray<T>(array: T[]): T[] {
    const arr = [...array];
    for (let i = arr.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [arr[i], arr[j]] = [arr[j], arr[i]];
    }
    return arr;
  }

  /**
   * Randomizes answer choices for a question while maintaining the correct answer key
   */
  static randomizeQuestionChoices(question: Question): Question {
    const originalChoices = [
      { key: 'A' as ChoiceKey, text: question.choices.A },
      { key: 'B' as ChoiceKey, text: question.choices.B },
      { key: 'C' as ChoiceKey, text: question.choices.C }
    ];

    const correctOriginalText = question.choices[question.correctAnswer];
    const shuffledChoices = this.shuffleArray(originalChoices);

    const newChoices: { A: string; B: string; C: string } = {
      A: shuffledChoices[0].text,
      B: shuffledChoices[1].text,
      C: shuffledChoices[2].text
    };

    let newCorrectAnswer: ChoiceKey = 'A';
    if (newChoices.B === correctOriginalText) newCorrectAnswer = 'B';
    if (newChoices.C === correctOriginalText) newCorrectAnswer = 'C';

    return {
      ...question,
      choices: newChoices,
      correctAnswer: newCorrectAnswer
    };
  }

  /**
   * Generates questions for an exam based on configuration and available bank
   */
  static buildExamQuestions(
    allAvailableQuestions: Question[],
    config: ExamConfig
  ): { session1: Question[]; session2: Question[] } {
    // 1. Topic Mock Mode
    if (config.mode === 'topic_mock' && config.topicName) {
      // Mock 1 questions are strictly reserved for Mock 1 analysis and never leaked into Topic Mocks or Practice Sessions
      const topicQuestions = allAvailableQuestions.filter(
        q => q.topic === config.topicName && !q.id.startsWith('MOCK1-')
      );
      let selected: Question[] = [];

      if (config.topicMockNumber === 1 && config.realism !== 'practice') {
        // Dedicated Partition 1: Topic Mock 1 (25 distinct questions, 0% overlap)
        const p1 = topicQuestions.filter(q => q.topicPartition === 'Topic Mock 1');
        const targetCount = config.questionCount || 25;
        selected = p1.length >= targetCount ? p1.slice(0, targetCount) : p1;
      } else if (config.topicMockNumber === 2 && config.realism !== 'practice') {
        // Dedicated Partition 2: Topic Mock 2 (25 distinct questions, 0% overlap)
        const p2 = topicQuestions.filter(q => q.topicPartition === 'Topic Mock 2');
        const targetCount = config.questionCount || 25;
        selected = p2.length >= targetCount ? p2.slice(0, targetCount) : p2;
      } else {
        // Dedicated Partition 3: Practice Session (Untimed, instant feedback & solutions, distinct practice questions)
        const p3 = topicQuestions.filter(q => q.topicPartition === 'Topic Practice Session');
        const targetCount = config.questionCount || p3.length;
        selected = p3.length >= targetCount ? p3.slice(0, targetCount) : p3;
      }

      if (config.randomizeQuestions) {
        selected = this.shuffleArray(selected);
      }
      if (config.randomizeChoices && config.realism === 'practice') {
        selected = selected.map(q => this.randomizeQuestionChoices(q));
      }

      return {
        session1: selected,
        session2: []
      };
    }

    // 2. Full Mocks or Multi-topic sets
    let pool = allAvailableQuestions;

    // Filter by specific Mock Exam Number if chosen
    if (config.mockExamNumber && config.mockExamNumber !== 'dynamic') {
      const prefix = `MOCK${config.mockExamNumber}-`;
      const mockSpecific = pool.filter(q => q.id.startsWith(prefix));
      if (mockSpecific.length > 0) {
        pool = mockSpecific;
      }
    }

    const s1Bank = pool.filter(q => q.session === 1);
    const s2Bank = pool.filter(q => q.session === 2);

    let s1Selected: Question[] = [];
    let s2Selected: Question[] = [];

    if (config.mode === 'full_mock') {
      // Full mock: 90 questions in Session 1, 90 questions in Session 2
      s1Selected = this.selectBalancedSessionQuestions(s1Bank, 1, 90);
      s2Selected = this.selectBalancedSessionQuestions(s2Bank, 2, 90);
    } else if (config.mode === 'session_1_only') {
      s1Selected = this.selectBalancedSessionQuestions(s1Bank, 1, config.questionCount || 90);
      s2Selected = [];
    } else if (config.mode === 'session_2_only') {
      s1Selected = [];
      s2Selected = this.selectBalancedSessionQuestions(s2Bank, 2, config.questionCount || 90);
    } else {
      // Custom Practice Mode
      const targetCount = config.questionCount || 30;
      let practicePool = pool;

      // Filter by custom topics if specified
      if (config.customTopics && config.customTopics.length > 0) {
        const topicSet = new Set(config.customTopics);
        practicePool = practicePool.filter(q => topicSet.has(q.topic));
      }

      // Filter by custom difficulty if specified
      if (config.customDifficulty && config.customDifficulty !== 'Mixed') {
        practicePool = practicePool.filter(q => q.difficulty === config.customDifficulty);
      }

      const shuffled = this.shuffleArray(practicePool);
      const selected = shuffled.slice(0, Math.min(targetCount, practicePool.length));

      // Separate into session 1 and session 2 for display consistency
      s1Selected = selected.filter(q => q.session === 1);
      s2Selected = selected.filter(q => q.session === 2);

      // If all are from session 2 or mixed in custom practice, keep session 1 as primary
      if (s1Selected.length === 0 && s2Selected.length > 0) {
        s1Selected = s2Selected;
        s2Selected = [];
      }
    }

    // Interleave and randomize question order
    if (config.randomizeQuestions) {
      s1Selected = this.interleaveTopics(s1Selected);
      s2Selected = this.interleaveTopics(s2Selected);
    }

    // Randomize answer choices ONLY for custom practice mode if explicitly enabled
    // Standard CFA Mock Exams (Mocks 1-5) must preserve authentic CFA choice order (A, B, C)
    const isMockExam = ['full_mock', 'session_1_only', 'session_2_only'].includes(config.mode) || (config.mockExamNumber !== undefined && config.mockExamNumber !== 'dynamic');
    if (config.randomizeChoices && !isMockExam && config.mode === 'custom_practice') {
      s1Selected = s1Selected.map(q => this.randomizeQuestionChoices(q));
      s2Selected = s2Selected.map(q => this.randomizeQuestionChoices(q));
    }

    return {
      session1: s1Selected,
      session2: s2Selected
    };
  }

  /**
   * Selects questions for a session strictly respecting topic weights
   */
  private static selectBalancedSessionQuestions(
    bank: Question[],
    sessionNum: 1 | 2,
    targetCount: number
  ): Question[] {
    const sessionTopics = sessionNum === 1 ? SESSION_1_TOPICS : SESSION_2_TOPICS;
    const selected: Question[] = [];
    const usedIds = new Set<string>();

    // Calculate count per topic
    sessionTopics.forEach(topic => {
      const weightDef = OFFICIAL_2026_TOPIC_WEIGHTS[topic];
      const count = targetCount === 90 
        ? weightDef.defaultCount180 
        : Math.max(1, Math.round((weightDef.defaultCount180 / 90) * targetCount));

      const topicPool = this.shuffleArray(bank.filter(q => q.topic === topic && !usedIds.has(q.id)));
      const chosen = topicPool.slice(0, Math.min(count, topicPool.length));

      chosen.forEach(q => {
        selected.push(q);
        usedIds.add(q.id);
      });
    });

    // If still short of targetCount due to small bank, fill from remaining
    if (selected.length < targetCount) {
      const remainingPool = this.shuffleArray(bank.filter(q => !usedIds.has(q.id)));
      const needed = targetCount - selected.length;
      remainingPool.slice(0, needed).forEach(q => {
        selected.push(q);
        usedIds.add(q.id);
      });
    }

    return selected;
  }

  /**
   * Interleaves topics in a round-robin / randomized queue so identical topics don't cluster
   */
  private static interleaveTopics(questions: Question[]): Question[] {
    if (questions.length <= 1) return questions;

    // Group by topic
    const topicBuckets: Record<string, Question[]> = {};
    questions.forEach(q => {
      if (!topicBuckets[q.topic]) topicBuckets[q.topic] = [];
      topicBuckets[q.topic].push(q);
    });

    // Shuffle inside each bucket
    Object.keys(topicBuckets).forEach(t => {
      topicBuckets[t] = this.shuffleArray(topicBuckets[t]);
    });

    const topicKeys = Object.keys(topicBuckets);
    const result: Question[] = [];
    let hasRemaining = true;

    while (hasRemaining) {
      hasRemaining = false;
      // Shuffle topic keys order each cycle to avoid fixed topic repetition patterns
      const cycleKeys = this.shuffleArray(topicKeys);
      for (const key of cycleKeys) {
        if (topicBuckets[key].length > 0) {
          result.push(topicBuckets[key].pop()!);
          hasRemaining = true;
        }
      }
    }

    return result;
  }

  /**
   * Generates a randomized Practice Quiz of N questions from the master question bank
   * with optional topic, difficulty, and source filters.
   */
  static buildPracticeQuizQuestions(
    allQuestions: Question[],
    config: {
      questionCount: number;
      topics?: CFATopic[];
      difficulty?: QuestionDifficulty | 'Mixed';
      randomizeChoices?: boolean;
      includeMocks?: boolean;
      includeCurriculum?: boolean;
      poolFilter?: QuestionPoolFilter;
      excludeQuestionIds?: string[] | Set<string>;
      specificQuestionIds?: string[];
      questionHistory?: Record<string, QuestionAttemptRecord>;
    }
  ): Question[] {
    let pool = [...allQuestions];

    // If specific question IDs are requested (e.g. retrying missed questions)
    if (config.specificQuestionIds && config.specificQuestionIds.length > 0) {
      const idSet = new Set(config.specificQuestionIds);
      pool = pool.filter(q => idSet.has(q.id));
    } else {
      // 1. Filter by question history pool filter (Unattempted only, Incorrect only, Attempted only)
      if (config.poolFilter && config.questionHistory) {
        if (config.poolFilter === 'UNATTEMPTED_ONLY') {
          pool = pool.filter(q => !config.questionHistory![q.id]);
        } else if (config.poolFilter === 'INCORRECT_ONLY') {
          pool = pool.filter(q => config.questionHistory![q.id] && config.questionHistory![q.id].lastOutcome === 'INCORRECT');
        } else if (config.poolFilter === 'ATTEMPTED_ONLY') {
          pool = pool.filter(q => !!config.questionHistory![q.id]);
        }
      }

      // 2. Exclude specific question IDs if provided
      if (config.excludeQuestionIds) {
        const excludeSet = config.excludeQuestionIds instanceof Set
          ? config.excludeQuestionIds
          : new Set(config.excludeQuestionIds);
        pool = pool.filter(q => !excludeSet.has(q.id));
      }

      // 3. Filter by source if specified (default: both true)
      const includeMocks = config.includeMocks !== false;
      const includeCurriculum = config.includeCurriculum !== false;
      if (!includeMocks || !includeCurriculum) {
        pool = pool.filter(q => {
          const isMock = q.id.startsWith('MOCK');
          if (isMock && !includeMocks) return false;
          if (!isMock && !includeCurriculum) return false;
          return true;
        });
      }

      // 4. Filter by topics if specified and not empty
      if (config.topics && config.topics.length > 0) {
        const topicSet = new Set(config.topics);
        pool = pool.filter(q => topicSet.has(q.topic));
      }

      // 5. Filter by difficulty if specified and not Mixed
      if (config.difficulty && config.difficulty !== 'Mixed') {
        pool = pool.filter(q => q.difficulty === config.difficulty);
      }
    }

    if (pool.length === 0) return [];

    // Shuffle the candidate pool
    const shuffledPool = this.shuffleArray(pool);

    // Clamp count to pool size (minimum 1, maximum pool.length)
    const targetCount = Math.max(1, Math.min(config.questionCount, shuffledPool.length));

    // Slice N questions
    let selected = shuffledPool.slice(0, targetCount);

    // Interleave topics so consecutive questions vary across topics if multi-topic
    if (!config.topics || config.topics.length > 1) {
      selected = this.interleaveTopics(selected);
    }

    // Optionally randomize choices
    if (config.randomizeChoices) {
      selected = selected.map(q => this.randomizeQuestionChoices(q));
    }

    return selected;
  }
}
