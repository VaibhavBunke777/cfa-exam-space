import {
  CFATopic,
  ChoiceKey,
  DifficultyMetric,
  ExamResult,
  PerformanceClassification,
  Question,
  QuestionDifficulty,
  QuestionTiming,
  TopicMetric
} from '../types';

export class ScoringService {
  /**
   * Helper to determine performance classification label
   */
  static getClassification(scorePercent: number): PerformanceClassification {
    if (scorePercent >= 80) return 'Excellent';
    if (scorePercent >= 70) return 'Strong';
    if (scorePercent >= 60) return 'Developing';
    return 'Needs Improvement';
  }

  /**
   * Evaluates the entire exam attempt and generates comprehensive metrics
   */
  static evaluateExam(
    session1Questions: Question[],
    session2Questions: Question[],
    session1Answers: Record<string, ChoiceKey>,
    session2Answers: Record<string, ChoiceKey>,
    timing: Record<string, QuestionTiming>,
    session1TimeSpentSec: number,
    session2TimeSpentSec: number
  ): ExamResult {
    const allQuestions = [...session1Questions, ...session2Questions];

    // Overall metrics
    let totalQuestions = allQuestions.length;
    let totalCorrect = 0;
    let totalAttempted = 0;
    let totalIncorrect = 0;
    let totalUnanswered = 0;

    // Session 1 metrics
    let s1Total = session1Questions.length;
    let s1Correct = 0;
    let s1Attempted = 0;
    let s1Incorrect = 0;
    let s1Unanswered = 0;

    // Session 2 metrics
    let s2Total = session2Questions.length;
    let s2Correct = 0;
    let s2Attempted = 0;
    let s2Incorrect = 0;
    let s2Unanswered = 0;

    // Topic map
    const topicMap: Record<string, {
      topic: CFATopic;
      session: 1 | 2;
      total: number;
      attempted: number;
      correct: number;
      incorrect: number;
      unanswered: number;
      timeSpentMs: number;
    }> = {};

    // Difficulty map
    const diffMap: Record<QuestionDifficulty, {
      total: number;
      attempted: number;
      correct: number;
      timeSpentMs: number;
    }> = {
      Easy: { total: 0, attempted: 0, correct: 0, timeSpentMs: 0 },
      Medium: { total: 0, attempted: 0, correct: 0, timeSpentMs: 0 },
      Hard: { total: 0, attempted: 0, correct: 0, timeSpentMs: 0 },
    };

    // Tracking timing insights
    let fastestQId: string | undefined;
    let slowestQId: string | undefined;
    let fastestTimeMs = Infinity;
    let slowestTimeMs = -1;

    // Fast vs slow bucket accuracy
    let fastCount = 0;
    let fastCorrect = 0;
    let normalCount = 0;
    let normalCorrect = 0;

    // Process Session 1
    session1Questions.forEach(q => {
      const ans = session1Answers[q.id];
      const isAttempted = ans !== undefined && ans !== null;
      const isCorrect = isAttempted && ans === q.correctAnswer;
      const timeMs = timing[q.id]?.totalTimeSpentMs || 0;

      if (isAttempted) {
        s1Attempted++;
        totalAttempted++;
        if (isCorrect) {
          s1Correct++;
          totalCorrect++;
        } else {
          s1Incorrect++;
          totalIncorrect++;
        }
      } else {
        s1Unanswered++;
        totalUnanswered++;
      }

      // Track fastest / slowest
      if (timeMs > 0) {
        if (timeMs < fastestTimeMs) {
          fastestTimeMs = timeMs;
          fastestQId = q.id;
        }
        if (timeMs > slowestTimeMs) {
          slowestTimeMs = timeMs;
          slowestQId = q.id;
        }
      }

      // Pace buckets (< 45s vs 45s-120s)
      const timeSec = timeMs / 1000;
      if (isAttempted) {
        if (timeSec < 45) {
          fastCount++;
          if (isCorrect) fastCorrect++;
        } else {
          normalCount++;
          if (isCorrect) normalCorrect++;
        }
      }

      // Topic accumulation
      if (!topicMap[q.topic]) {
        topicMap[q.topic] = {
          topic: q.topic,
          session: 1,
          total: 0,
          attempted: 0,
          correct: 0,
          incorrect: 0,
          unanswered: 0,
          timeSpentMs: 0
        };
      }
      topicMap[q.topic].total++;
      topicMap[q.topic].timeSpentMs += timeMs;
      if (isAttempted) {
        topicMap[q.topic].attempted++;
        if (isCorrect) topicMap[q.topic].correct++;
        else topicMap[q.topic].incorrect++;
      } else {
        topicMap[q.topic].unanswered++;
      }

      // Difficulty accumulation
      diffMap[q.difficulty].total++;
      diffMap[q.difficulty].timeSpentMs += timeMs;
      if (isAttempted) {
        diffMap[q.difficulty].attempted++;
        if (isCorrect) diffMap[q.difficulty].correct++;
      }
    });

    // Process Session 2
    session2Questions.forEach(q => {
      const ans = session2Answers[q.id];
      const isAttempted = ans !== undefined && ans !== null;
      const isCorrect = isAttempted && ans === q.correctAnswer;
      const timeMs = timing[q.id]?.totalTimeSpentMs || 0;

      if (isAttempted) {
        s2Attempted++;
        totalAttempted++;
        if (isCorrect) {
          s2Correct++;
          totalCorrect++;
        } else {
          s2Incorrect++;
          totalIncorrect++;
        }
      } else {
        s2Unanswered++;
        totalUnanswered++;
      }

      // Track fastest / slowest
      if (timeMs > 0) {
        if (timeMs < fastestTimeMs) {
          fastestTimeMs = timeMs;
          fastestQId = q.id;
        }
        if (timeMs > slowestTimeMs) {
          slowestTimeMs = timeMs;
          slowestQId = q.id;
        }
      }

      // Pace buckets
      const timeSec = timeMs / 1000;
      if (isAttempted) {
        if (timeSec < 45) {
          fastCount++;
          if (isCorrect) fastCorrect++;
        } else {
          normalCount++;
          if (isCorrect) normalCorrect++;
        }
      }

      // Topic accumulation
      if (!topicMap[q.topic]) {
        topicMap[q.topic] = {
          topic: q.topic,
          session: 2,
          total: 0,
          attempted: 0,
          correct: 0,
          incorrect: 0,
          unanswered: 0,
          timeSpentMs: 0
        };
      }
      topicMap[q.topic].total++;
      topicMap[q.topic].timeSpentMs += timeMs;
      if (isAttempted) {
        topicMap[q.topic].attempted++;
        if (isCorrect) topicMap[q.topic].correct++;
        else topicMap[q.topic].incorrect++;
      } else {
        topicMap[q.topic].unanswered++;
      }

      // Difficulty accumulation
      diffMap[q.difficulty].total++;
      diffMap[q.difficulty].timeSpentMs += timeMs;
      if (isAttempted) {
        diffMap[q.difficulty].attempted++;
        if (isCorrect) diffMap[q.difficulty].correct++;
      }
    });

    const totalTimeSpentSec = session1TimeSpentSec + session2TimeSpentSec;
    const overallScorePercent = totalQuestions > 0 ? Math.round((totalCorrect / totalQuestions) * 100) : 0;
    const s1ScorePercent = s1Total > 0 ? Math.round((s1Correct / s1Total) * 100) : 0;
    const s2ScorePercent = s2Total > 0 ? Math.round((s2Correct / s2Total) * 100) : 0;
    const avgTimePerQuestionSec = totalQuestions > 0 ? Math.round(totalTimeSpentSec / totalQuestions) : 0;

    // Convert topic map to TopicMetric record
    const topicPerformance: Record<string, TopicMetric> = {};
    const topicArray: { topic: CFATopic; scorePercent: number; total: number; avgTimeSec: number }[] = [];

    Object.keys(topicMap).forEach(key => {
      const item = topicMap[key];
      const pct = item.total > 0 ? Math.round((item.correct / item.total) * 100) : 0;
      const timeSec = Math.round(item.timeSpentMs / 1000);
      const avgTimeSec = item.total > 0 ? Math.round(timeSec / item.total) : 0;
      const classification = this.getClassification(pct);

      topicPerformance[key] = {
        topic: item.topic,
        session: item.session,
        total: item.total,
        attempted: item.attempted,
        correct: item.correct,
        incorrect: item.incorrect,
        unanswered: item.unanswered,
        scorePercent: pct,
        timeSpentSec: timeSec,
        avgTimeSec: avgTimeSec,
        classification: classification
      };

      topicArray.push({
        topic: item.topic,
        scorePercent: pct,
        total: item.total,
        avgTimeSec: avgTimeSec
      });
    });

    // Sort topics by score to find strongest and weakest
    topicArray.sort((a, b) => b.scorePercent - a.scorePercent);
    const strongestTopics = topicArray.slice(0, 3).map(t => t.topic);
    const weakestTopics = [...topicArray].reverse().slice(0, 3).map(t => t.topic);

    // Difficulty performance
    const difficultyPerformance: Record<QuestionDifficulty, DifficultyMetric> = {
      Easy: {
        difficulty: 'Easy',
        total: diffMap.Easy.total,
        attempted: diffMap.Easy.attempted,
        correct: diffMap.Easy.correct,
        scorePercent: diffMap.Easy.total > 0 ? Math.round((diffMap.Easy.correct / diffMap.Easy.total) * 100) : 0,
        avgTimeSec: diffMap.Easy.total > 0 ? Math.round((diffMap.Easy.timeSpentMs / 1000) / diffMap.Easy.total) : 0
      },
      Medium: {
        difficulty: 'Medium',
        total: diffMap.Medium.total,
        attempted: diffMap.Medium.attempted,
        correct: diffMap.Medium.correct,
        scorePercent: diffMap.Medium.total > 0 ? Math.round((diffMap.Medium.correct / diffMap.Medium.total) * 100) : 0,
        avgTimeSec: diffMap.Medium.total > 0 ? Math.round((diffMap.Medium.timeSpentMs / 1000) / diffMap.Medium.total) : 0
      },
      Hard: {
        difficulty: 'Hard',
        total: diffMap.Hard.total,
        attempted: diffMap.Hard.attempted,
        correct: diffMap.Hard.correct,
        scorePercent: diffMap.Hard.total > 0 ? Math.round((diffMap.Hard.correct / diffMap.Hard.total) * 100) : 0,
        avgTimeSec: diffMap.Hard.total > 0 ? Math.round((diffMap.Hard.timeSpentMs / 1000) / diffMap.Hard.total) : 0
      }
    };

    // Formulate intelligent, actionable observations & insights
    const insights: string[] = [];
    const timeInsights: string[] = [];

    if (weakestTopics.length > 0) {
      const lowestTopic = weakestTopics[0];
      const lowestScore = topicPerformance[lowestTopic]?.scorePercent ?? 0;
      insights.push(`Your lowest scoring area is ${lowestTopic} (${lowestScore}%). Dedicate focused revision to this section.`);
    }

    if (strongestTopics.length > 0) {
      const topTopic = strongestTopics[0];
      const topScore = topicPerformance[topTopic]?.scorePercent ?? 0;
      insights.push(`Strong performance demonstrated in ${topTopic} with an accuracy of ${topScore}%.`);
    }

    if (totalUnanswered > 0) {
      insights.push(`You left ${totalUnanswered} question(s) blank. Note that the CFA exam does not penalize incorrect guesses—always select an answer.`);
    }

    if (avgTimePerQuestionSec > 90) {
      timeInsights.push(`Average time per question was ${avgTimePerQuestionSec}s (above the 90s recommended pace). Practice pacing to avoid time crunches.`);
    } else {
      timeInsights.push(`Solid time discipline: average time per question was ${avgTimePerQuestionSec}s (within the 90s target pace).`);
    }

    if (fastCount > 5) {
      const fastAcc = Math.round((fastCorrect / fastCount) * 100);
      const normAcc = normalCount > 0 ? Math.round((normalCorrect / normalCount) * 100) : 0;
      if (fastAcc < normAcc - 15) {
        timeInsights.push(`Accuracy dropped to ${fastAcc}% on ${fastCount} questions answered in under 45s (vs ${normAcc}% on deliberate questions). Avoid rushing through questions.`);
      }
    }

    // Identify highest time consumption topic
    let maxTimeTopic: string = '';
    let maxTopicAvgTime = 0;
    topicArray.forEach(t => {
      if (t.avgTimeSec > maxTopicAvgTime) {
        maxTopicAvgTime = t.avgTimeSec;
        maxTimeTopic = t.topic;
      }
    });

    if (maxTopicAvgTime > 105 && maxTimeTopic) {
      timeInsights.push(`You spent an average of ${maxTopicAvgTime}s on ${maxTimeTopic}, significantly higher than your overall average.`);
    }

    return {
      overall: {
        total: totalQuestions,
        attempted: totalAttempted,
        correct: totalCorrect,
        incorrect: totalIncorrect,
        unanswered: totalUnanswered,
        scorePercent: overallScorePercent,
        timeSpentSec: totalTimeSpentSec,
        avgTimePerQuestionSec: avgTimePerQuestionSec,
        classification: this.getClassification(overallScorePercent)
      },
      session1: {
        total: s1Total,
        attempted: s1Attempted,
        correct: s1Correct,
        incorrect: s1Incorrect,
        unanswered: s1Unanswered,
        scorePercent: s1ScorePercent,
        timeSpentSec: session1TimeSpentSec,
        avgTimePerQuestionSec: s1Attempted > 0 ? Math.round(session1TimeSpentSec / s1Attempted) : 0
      },
      session2: {
        total: s2Total,
        attempted: s2Attempted,
        correct: s2Correct,
        incorrect: s2Incorrect,
        unanswered: s2Unanswered,
        scorePercent: s2ScorePercent,
        timeSpentSec: session2TimeSpentSec,
        avgTimePerQuestionSec: s2Attempted > 0 ? Math.round(session2TimeSpentSec / s2Attempted) : 0
      },
      topicPerformance,
      difficultyPerformance,
      strongestTopics,
      weakestTopics,
      insights,
      timeInsights,
      fastestQuestionId: fastestQId,
      slowestQuestionId: slowestQId,
      fastestTimeSec: fastestTimeMs !== Infinity ? Math.round(fastestTimeMs / 1000) : undefined,
      slowestTimeSec: slowestTimeMs !== -1 ? Math.round(slowestTimeMs / 1000) : undefined
    };
  }
}
