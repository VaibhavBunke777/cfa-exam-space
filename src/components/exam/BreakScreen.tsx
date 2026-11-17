import React, { useState, useEffect } from 'react';
import {
  Coffee,
  Play,
  CheckCircle2,
  XCircle,
  Award,
  BookOpen,
  ArrowRight,
  Save,
  Check
} from 'lucide-react';
import { ExamConfig, Question, ChoiceKey, QuestionTiming, OFFICIAL_2026_TOPIC_WEIGHTS } from '../../types';
import { QuestionReview } from '../analytics/QuestionReview';

interface BreakScreenProps {
  session1Questions: Question[];
  session1Answers: Record<string, ChoiceKey>;
  session1Marked: Record<string, boolean>;
  session1TimeSpentSec: number;
  timing?: Record<string, QuestionTiming>;
  config: ExamConfig;
  onStartSession2: () => void;
  onSaveAndExit?: () => void;
}

export const BreakScreen: React.FC<BreakScreenProps> = ({
  session1Questions,
  session1Answers,
  session1Marked,
  session1TimeSpentSec,
  timing: _timing = {},
  config,
  onStartSession2,
  onSaveAndExit
}) => {
  const [breakRemainingSec, setBreakRemainingSec] = useState<number>(config.breakDurationSec || 1800);
  const [breakDurationOption, setBreakDurationOption] = useState<number>(config.breakDurationSec || 1800);
  const [isBreakPaused, setIsBreakPaused] = useState<boolean>(false);
  const [showReviewModal, setShowReviewModal] = useState<boolean>(false);

  // Timer countdown for the optional standard 30-min break
  useEffect(() => {
    if (breakRemainingSec <= 0 || isBreakPaused) return;
    const interval = setInterval(() => {
      setBreakRemainingSec(prev => Math.max(0, prev - 1));
    }, 1000);
    return () => clearInterval(interval);
  }, [breakRemainingSec, isBreakPaused]);

  const handleSetDuration = (secs: number) => {
    setBreakDurationOption(secs);
    setBreakRemainingSec(secs);
    setIsBreakPaused(false);
  };

  const formatTime = (secs: number) => {
    const m = Math.floor(secs / 60);
    const s = secs % 60;
    return `${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
  };

  // Performance calculations
  const totalQuestions = session1Questions.length;
  const answeredCount = Object.keys(session1Answers).length;
  const unansweredCount = Math.max(0, totalQuestions - answeredCount);
  const markedCount = Object.values(session1Marked).filter(Boolean).length;

  let correctCount = 0;
  session1Questions.forEach(q => {
    if (session1Answers[q.id] === q.correctAnswer) {
      correctCount++;
    }
  });

  const incorrectCount = answeredCount - correctCount;
  const scorePct = totalQuestions > 0 ? Math.round((correctCount / totalQuestions) * 1000) / 10 : 0;
  const isPassingMps = scorePct >= 70;
  const isBorderline = scorePct >= 65 && scorePct < 70;

  // Pace metrics
  const avgTimePerQuestion = answeredCount > 0 ? Math.round(session1TimeSpentSec / answeredCount) : 0;
  const timeHours = Math.floor(session1TimeSpentSec / 3600);
  const timeMins = Math.floor((session1TimeSpentSec % 3600) / 60);

  // Topic Breakdown
  const topicBreakdown = React.useMemo(() => {
    const groups = new Map<string, Question[]>();
    session1Questions.forEach(q => {
      const list = groups.get(q.topic) || [];
      list.push(q);
      groups.set(q.topic, list);
    });

    return Array.from(groups.entries()).map(([topicName, questions]) => {
      const topicTotal = questions.length;
      const topicAnswered = questions.filter(q => session1Answers[q.id] !== undefined).length;
      const topicCorrect = questions.filter(q => session1Answers[q.id] === q.correctAnswer).length;
      const topicPct = topicTotal > 0 ? Math.round((topicCorrect / topicTotal) * 1000) / 10 : 0;
      const weightInfo = OFFICIAL_2026_TOPIC_WEIGHTS[topicName as keyof typeof OFFICIAL_2026_TOPIC_WEIGHTS];

      return {
        topic: topicName,
        total: topicTotal,
        answered: topicAnswered,
        correct: topicCorrect,
        scorePct: topicPct,
        weight: weightInfo ? `${Math.round(weightInfo.min * 100)}–${Math.round(weightInfo.max * 100)}%` : 'Topic Weight'
      };
    });
  }, [session1Questions, session1Answers]);


  return (
    <div className="min-h-[calc(100vh-3.5rem)] bg-slate-100 py-8 px-4 sm:px-6 lg:px-8 text-slate-900">
      <div className="mx-auto max-w-5xl space-y-6">
        {/* Banner Header */}
        <div className="rounded-2xl border border-slate-300 bg-white p-6 sm:p-8 shadow-sm">
          <div className="flex flex-col md:flex-row items-center justify-between gap-6 border-b border-slate-200 pb-6">
            <div className="flex items-center space-x-4">
              <div className="flex h-16 w-16 shrink-0 items-center justify-center rounded-2xl bg-emerald-100 text-emerald-700 shadow-inner">
                <CheckCircle2 className="w-10 h-10" />
              </div>
              <div>
                <div className="flex items-center space-x-2">
                  <span className="inline-flex items-center rounded-md bg-blue-100 px-2.5 py-0.5 text-xs font-bold text-blue-800">
                    Session 1 of 2 Complete
                  </span>
                  <span className="text-xs text-slate-500 font-medium">
                    {totalQuestions} Questions Evaluated
                  </span>
                </div>
                <h1 className="mt-1 text-2xl sm:text-3xl font-extrabold tracking-tight text-slate-900">
                  Session 1 Performance Summary
                </h1>
                <p className="mt-1 text-xs sm:text-sm text-slate-600">
                  Review your instant performance metrics below before deciding when to tackle Session 2.
                </p>
              </div>
            </div>

            {/* Overall Score Badge */}
            <div className="flex flex-col items-center sm:items-end text-center sm:text-right">
              <div className="text-xs font-bold uppercase tracking-wider text-slate-500 mb-1">
                Session 1 Score
              </div>
              <div className="flex items-baseline space-x-2">
                <span className={`text-4xl sm:text-5xl font-extrabold font-mono ${
                  isPassingMps ? 'text-emerald-600' : isBorderline ? 'text-amber-600' : 'text-rose-600'
                }`}>
                  {scorePct}%
                </span>
                <span className="text-sm font-semibold text-slate-500">
                  ({correctCount}/{totalQuestions})
                </span>
              </div>
              <div className="mt-2">
                {isPassingMps ? (
                  <span className="inline-flex items-center space-x-1 rounded-full bg-emerald-100 px-3 py-1 text-xs font-bold text-emerald-800">
                    <Check className="w-3.5 h-3.5" />
                    <span>Above Estimated 70% MPS Benchmark</span>
                  </span>
                ) : isBorderline ? (
                  <span className="inline-flex items-center space-x-1 rounded-full bg-amber-100 px-3 py-1 text-xs font-bold text-amber-800">
                    <Award className="w-3.5 h-3.5" />
                    <span>Borderline MPS Range (65%–69%)</span>
                  </span>
                ) : (
                  <span className="inline-flex items-center space-x-1 rounded-full bg-rose-100 px-3 py-1 text-xs font-bold text-rose-800">
                    <XCircle className="w-3.5 h-3.5" />
                    <span>Below Estimated 70% MPS Benchmark</span>
                  </span>
                )}
              </div>
            </div>
          </div>

          {/* Stat Counters Grid */}
          <div className="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6 text-center">
            <div className="rounded-xl border border-emerald-200 bg-emerald-50/50 p-3.5">
              <div className="text-xs font-semibold text-emerald-700">Correct</div>
              <div className="mt-1 text-2xl font-bold font-mono text-emerald-900">{correctCount}</div>
              <div className="text-[11px] text-emerald-600 font-medium">{Math.round((correctCount/totalQuestions)*100)}% of total</div>
            </div>

            <div className="rounded-xl border border-rose-200 bg-rose-50/50 p-3.5">
              <div className="text-xs font-semibold text-rose-700">Incorrect</div>
              <div className="mt-1 text-2xl font-bold font-mono text-rose-900">{incorrectCount}</div>
              <div className="text-[11px] text-rose-600 font-medium">{Math.round((incorrectCount/totalQuestions)*100)}% of total</div>
            </div>

            <div className="rounded-xl border border-slate-200 bg-slate-50 p-3.5">
              <div className="text-xs font-semibold text-slate-600">Unanswered</div>
              <div className="mt-1 text-2xl font-bold font-mono text-slate-800">{unansweredCount}</div>
              <div className="text-[11px] text-slate-500 font-medium">{Math.round((unansweredCount/totalQuestions)*100)}% of total</div>
            </div>

            <div className="rounded-xl border border-indigo-200 bg-indigo-50/50 p-3.5">
              <div className="text-xs font-semibold text-indigo-700">Marked for Review</div>
              <div className="mt-1 text-2xl font-bold font-mono text-indigo-900">{markedCount}</div>
              <div className="text-[11px] text-indigo-600 font-medium">flagged items</div>
            </div>

            <div className="rounded-xl border border-slate-200 bg-slate-50 p-3.5">
              <div className="text-xs font-semibold text-slate-600">Time Spent</div>
              <div className="mt-1 text-2xl font-bold font-mono text-slate-800">
                {timeHours > 0 ? `${timeHours}h ${timeMins}m` : `${timeMins}m`}
              </div>
              <div className="text-[11px] text-slate-500 font-medium">of 2h 15m limit</div>
            </div>

            <div className="rounded-xl border border-slate-200 bg-slate-50 p-3.5">
              <div className="text-xs font-semibold text-slate-600">Average Pace</div>
              <div className="mt-1 text-2xl font-bold font-mono text-slate-800">{avgTimePerQuestion}s</div>
              <div className="text-[11px] text-slate-500 font-medium">CFA Target: 90s</div>
            </div>
          </div>
        </div>

        {/* Topic-by-Topic Breakdown */}
        <div className="rounded-2xl border border-slate-300 bg-white p-6 shadow-sm">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h2 className="text-lg font-bold text-slate-900">Session 1 Topic Performance</h2>
              <p className="text-xs text-slate-500">
                Evaluation of the 5 foundational CFA topics tested in Session 1 against the 70% passing threshold.
              </p>
            </div>
            <span className="text-xs font-semibold text-slate-500 hidden sm:inline-block">
              Benchmark: 70% MPS
            </span>
          </div>

          <div className="divide-y divide-slate-100 overflow-x-auto">
            <table className="w-full text-left text-sm">
              <thead className="border-b border-slate-200 bg-slate-50 text-xs font-semibold uppercase tracking-wider text-slate-600">
                <tr>
                  <th className="py-3 px-4">CFA Topic</th>
                  <th className="py-3 px-4 text-center">Questions</th>
                  <th className="py-3 px-4 text-center">Score</th>
                  <th className="py-3 px-4 text-left min-w-[140px]">Proficiency vs 70% Benchmark</th>
                  <th className="py-3 px-4 text-right">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {topicBreakdown.map(tb => {
                  const pass = tb.scorePct >= 70;
                  const border = tb.scorePct >= 65 && tb.scorePct < 70;

                  return (
                    <tr key={tb.topic} className="hover:bg-slate-50/75 transition-colors">
                      <td className="py-3.5 px-4">
                        <div className="font-semibold text-slate-900">{tb.topic}</div>
                        <div className="text-xs text-slate-500">Exam Weight: {tb.weight}</div>
                      </td>
                      <td className="py-3.5 px-4 text-center font-mono text-slate-700">
                        {tb.correct} / {tb.total}
                      </td>
                      <td className="py-3.5 px-4 text-center font-mono font-bold">
                        <span className={pass ? 'text-emerald-600' : border ? 'text-amber-600' : 'text-rose-600'}>
                          {tb.scorePct}%
                        </span>
                      </td>
                      <td className="py-3.5 px-4">
                        <div className="relative w-full bg-slate-200 h-2.5 rounded-full overflow-hidden">
                          <div
                            className={`h-full rounded-full ${pass ? 'bg-emerald-500' : border ? 'bg-amber-500' : 'bg-rose-500'}`}
                            style={{ width: `${Math.min(100, Math.max(0, tb.scorePct))}%` }}
                          />
                          {/* 70% vertical benchmark marker */}
                          <div
                            className="absolute top-0 bottom-0 w-0.5 bg-slate-700 z-10"
                            style={{ left: '70%' }}
                            title="70% MPS Benchmark"
                          />
                        </div>
                      </td>
                      <td className="py-3.5 px-4 text-right">
                        {pass ? (
                          <span className="inline-flex items-center rounded-md bg-emerald-50 px-2.5 py-1 text-xs font-semibold text-emerald-700 border border-emerald-200">
                            Proficient
                          </span>
                        ) : border ? (
                          <span className="inline-flex items-center rounded-md bg-amber-50 px-2.5 py-1 text-xs font-semibold text-amber-700 border border-amber-200">
                            Borderline
                          </span>
                        ) : (
                          <span className="inline-flex items-center rounded-md bg-rose-50 px-2.5 py-1 text-xs font-semibold text-rose-700 border border-rose-200">
                            Needs Review
                          </span>
                        )}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>

          <div className="mt-4 pt-4 border-t border-slate-100 flex flex-wrap items-center justify-between gap-3">
            <button
              onClick={() => setShowReviewModal(true)}
              className="inline-flex items-center space-x-2 rounded-lg bg-blue-600 hover:bg-blue-700 px-4 py-2.5 text-xs font-bold text-white shadow-xs transition-colors"
            >
              <BookOpen className="w-4 h-4" />
              <span>Review Session 1 Questions & Solutions</span>
            </button>
            <span className="text-xs text-slate-500">
              Session 2 will test: Equities, Fixed Income, Derivatives, Alternatives, & Portfolio Construction.
            </span>
          </div>
        </div>

        {/* Fullscreen CBT Question Review Modal */}
        {showReviewModal && (
          <div className="fixed inset-0 z-50 bg-slate-900 flex flex-col">
            <QuestionReview
              sessionQuestions={session1Questions}
              sessionAnswers={session1Answers}
              sessionMarked={session1Marked}
              timing={_timing}
              title="Session 1 Performance & Solution Analysis"
              onBackToResults={() => setShowReviewModal(false)}
            />
          </div>
        )}

        {/* Break & Flexible Session 2 Scheduling Section */}
        <div className="rounded-2xl border border-slate-300 bg-white p-6 sm:p-8 shadow-sm">
          <div className="flex items-center space-x-3 text-slate-900 font-bold mb-2">
            <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-blue-100 text-blue-700">
              <Coffee className="w-5 h-5" />
            </div>
            <div>
              <h2 className="text-lg font-bold text-slate-900">Break Period & Flexible Session 2 Scheduling</h2>
              <p className="text-xs text-slate-500 font-normal">
                Take Session 2 now or pause and take it anytime later. Your Session 1 score is locked and safe.
              </p>
            </div>
          </div>

          {/* Explanation Alert */}
          <div className="my-4 rounded-xl border border-blue-200 bg-blue-50/70 p-4 text-xs text-blue-950 leading-relaxed">
            <p className="font-bold text-blue-900 mb-1">
              No Fixed Time Limit on Your Break:
            </p>
            <p>
              Under real Prometric exam conditions, candidates receive an optional 30-minute break. However, because preparing for the CFA exam requires balancing demanding professional schedules, <strong>your exam progress is automatically saved</strong>. You can choose to start Session 2 immediately, take a standard timed break, or click <strong>Save & Return to Dashboard</strong> to resume Session 2 whenever you have time today or on another day.
            </p>
          </div>

          {/* Break Timer Controls (for candidates wanting standard 30-min simulation) */}
          <div className="my-6 rounded-xl border border-slate-200 bg-slate-50 p-6 flex flex-col items-center justify-center text-center">
            <div className="text-xs font-bold uppercase tracking-wider text-slate-500 mb-2">
              Optional Prometric Break Timer
            </div>

            <div className="inline-flex flex-col items-center justify-center rounded-2xl bg-slate-900 px-8 py-4 text-white shadow-md font-mono">
              <div className="text-[10px] uppercase font-bold tracking-widest text-slate-400 font-sans mb-0.5">
                Break Time Left
              </div>
              <div className="text-4xl sm:text-5xl font-extrabold tracking-wider text-emerald-400">
                {formatTime(breakRemainingSec)}
              </div>
            </div>

            <div className="mt-4 flex flex-wrap items-center justify-center gap-2 text-xs">
              <span className="text-slate-600 font-medium">Timer Preset:</span>
              {[
                { label: 'Skip (0m)', val: 0 },
                { label: '10 min', val: 600 },
                { label: '20 min', val: 1200 },
                { label: '30 min (Official)', val: 1800 }
              ].map(item => (
                <button
                  key={item.val}
                  onClick={() => handleSetDuration(item.val)}
                  className={`rounded-md px-3 py-1.5 font-semibold transition-colors ${
                    breakDurationOption === item.val
                      ? 'bg-blue-600 text-white shadow-xs'
                      : 'bg-white text-slate-700 border border-slate-300 hover:bg-slate-100'
                  }`}
                >
                  {item.label}
                </button>
              ))}
            </div>
          </div>

          {/* Session 2 Content Blueprint */}
          <div className="rounded-xl border border-slate-200 bg-slate-50 p-4 text-xs text-slate-700 space-y-1.5 mb-6">
            <div className="font-bold text-slate-900 flex items-center space-x-1.5">
              <span>Session 2 Blueprint (90 Questions • 135 Minutes):</span>
            </div>
            <div className="text-slate-600">
              • Equities (11–14%) • Fixed Income (11–14%) • Derivatives (5–8%) • Alternative Investments (7–10%) • Portfolio Construction (8–11%)
            </div>
          </div>

          {/* Action Buttons */}
          <div className="flex flex-col sm:flex-row items-center justify-between gap-3 pt-2 border-t border-slate-200">
            {onSaveAndExit && (
              <button
                onClick={onSaveAndExit}
                className="w-full sm:w-auto inline-flex items-center justify-center space-x-2 rounded-xl border border-slate-300 bg-white px-5 py-3 text-sm font-bold text-slate-700 hover:bg-slate-50 shadow-xs transition-colors"
              >
                <Save className="w-4 h-4 text-slate-600" />
                <span>Save & Return to Dashboard (Take Session 2 Later)</span>
              </button>
            )}

            <button
              onClick={onStartSession2}
              className="w-full sm:w-auto inline-flex items-center justify-center space-x-2 rounded-xl bg-blue-600 px-7 py-3.5 text-sm font-bold text-white shadow-md hover:bg-blue-700 transition-colors"
            >
              <Play className="w-4 h-4 fill-white" />
              <span>START SESSION 2 NOW (135 MIN)</span>
              <ArrowRight className="w-4 h-4 ml-1" />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
