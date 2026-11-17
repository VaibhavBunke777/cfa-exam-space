import React, { useState, useMemo } from 'react';
import {
  Clock,
  BarChart3,
  AlertTriangle,
  Printer,
  RotateCcw,
  BookOpen,
  ArrowRight,
  ShieldCheck,
  Zap,
  Layers,
  Scale,
  Bookmark,
  ExternalLink,
  Search,
  CheckCircle2
} from 'lucide-react';
import { ExamAttempt, ExamResult, PerformanceClassification, CFATopic } from '../../types';
import { ScoringService } from '../../services/scoringService';
import { LOSAnalysisService, AttemptLOSAnalysis } from '../../services/losAnalysisService';

interface ResultsDashboardProps {
  attempt: ExamAttempt;
  onReviewQuestions: (sessionFilter?: 'ALL' | 1 | 2, questionIndex?: number) => void;
  onRetakeExam: () => void;
  onReturnHome: () => void;
}

export const ResultsDashboard: React.FC<ResultsDashboardProps> = ({
  attempt,
  onReviewQuestions,
  onRetakeExam,
  onReturnHome
}) => {
  const result: ExamResult = attempt.result;

  const isDualSession =
    (attempt.session1Questions?.length > 0 && attempt.session2Questions?.length > 0) ||
    ((result.session1?.total ?? 0) > 0 && (result.session2?.total ?? 0) > 0);

  const [activeScope, setActiveScope] = useState<'COLLECTIVE' | 'SESSION_1' | 'SESSION_2'>('COLLECTIVE');

  const getClassificationBadge = (classification: PerformanceClassification) => {
    switch (classification) {
      case 'Excellent':
        return 'bg-emerald-100 text-emerald-800 border-emerald-300';
      case 'Strong':
        return 'bg-blue-100 text-blue-800 border-blue-300';
      case 'Developing':
        return 'bg-amber-100 text-amber-800 border-amber-300';
      case 'Needs Improvement':
        return 'bg-rose-100 text-rose-800 border-rose-300';
    }
  };

  const formatSecs = (secs: number) => {
    const h = Math.floor(secs / 3600);
    const m = Math.floor((secs % 3600) / 60);
    const s = secs % 60;
    if (h > 0) return `${h}h ${m}m ${s}s`;
    return `${m}m ${s}s`;
  };

  const handlePrint = () => {
    window.print();
  };

  const s1Pace = result.session1.avgTimePerQuestionSec ?? (result.session1.attempted > 0 ? Math.round(result.session1.timeSpentSec / result.session1.attempted) : 0);
  const s2Pace = result.session2.avgTimePerQuestionSec ?? (result.session2.attempted > 0 ? Math.round(result.session2.timeSpentSec / result.session2.attempted) : 0);
  const overallPace = result.overall.avgTimePerQuestionSec ?? (result.overall.attempted > 0 ? Math.round(result.overall.timeSpentSec / result.overall.attempted) : 0);

  // Dynamically compute metrics for the selected active scope
  const activeMetrics = useMemo(() => {
    if (activeScope === 'SESSION_1') {
      return {
        scopeLabel: 'Session 1 (Morning Session)',
        subtitle: 'Ethics, Quant, Econ, FSA, Corporate Finance • 90 Questions',
        scorePercent: result.session1.scorePercent,
        correct: result.session1.correct,
        total: result.session1.total,
        attempted: result.session1.attempted,
        incorrect: result.session1.incorrect,
        unanswered: result.session1.unanswered,
        timeSpentSec: result.session1.timeSpentSec,
        avgTimePerQuestionSec: s1Pace,
        classification: ScoringService.getClassification(result.session1.scorePercent)
      };
    }
    if (activeScope === 'SESSION_2') {
      return {
        scopeLabel: 'Session 2 (Afternoon Session)',
        subtitle: 'Equities, Fixed Income, Derivatives, Alt Inv, Portfolio • 90 Questions',
        scorePercent: result.session2.scorePercent,
        correct: result.session2.correct,
        total: result.session2.total,
        attempted: result.session2.attempted,
        incorrect: result.session2.incorrect,
        unanswered: result.session2.unanswered,
        timeSpentSec: result.session2.timeSpentSec,
        avgTimePerQuestionSec: s2Pace,
        classification: ScoringService.getClassification(result.session2.scorePercent)
      };
    }
    return {
      scopeLabel: 'Collective Full Mock Score (Both Sessions)',
      subtitle: 'Combined 180-Question Mock Exam • Morning (Session 1) + Afternoon (Session 2)',
      scorePercent: result.overall.scorePercent,
      correct: result.overall.correct,
      total: result.overall.total,
      attempted: result.overall.attempted,
      incorrect: result.overall.incorrect,
      unanswered: result.overall.unanswered,
      timeSpentSec: result.overall.timeSpentSec,
      avgTimePerQuestionSec: overallPace,
      classification: result.overall.classification
    };
  }, [activeScope, result, s1Pace, s2Pace, overallPace]);

  // Topic metrics filtered by active scope
  const filteredTopics = useMemo(() => {
    const all = Object.values(result.topicPerformance || {});
    if (activeScope === 'SESSION_1') {
      return all.filter(t => t.session === 1);
    }
    if (activeScope === 'SESSION_2') {
      return all.filter(t => t.session === 2);
    }
    return all;
  }, [activeScope, result.topicPerformance]);

  // Priority areas to review (weakest topics)
  const filteredWeakest = useMemo(() => {
    if (activeScope === 'COLLECTIVE') return result.weakestTopics;
    return filteredTopics
      .filter(t => t.scorePercent < 70)
      .sort((a, b) => a.scorePercent - b.scorePercent)
      .slice(0, 3)
      .map(t => t.topic);
  }, [activeScope, filteredTopics, result.weakestTopics]);

  // Strong areas
  const filteredStrongest = useMemo(() => {
    if (activeScope === 'COLLECTIVE') return result.strongestTopics;
    return filteredTopics
      .filter(t => t.scorePercent >= 70)
      .sort((a, b) => b.scorePercent - a.scorePercent)
      .slice(0, 3)
      .map(t => t.topic);
  }, [activeScope, filteredTopics, result.strongestTopics]);

  const s1Pass = result.session1.scorePercent >= 70;
  const s2Pass = result.session2.scorePercent >= 70;
  const overallPass = result.overall.scorePercent >= 70;
  const sessionDelta = (result.session1.scorePercent - result.session2.scorePercent).toFixed(1);

  // Schweser Secret Sauce LOS Analysis for active scope
  const losAnalysis: AttemptLOSAnalysis = useMemo(() => {
    const sessionFilter = activeScope === 'SESSION_1' ? 1 : activeScope === 'SESSION_2' ? 2 : 'ALL';
    return LOSAnalysisService.analyzeAttemptLOS(attempt, sessionFilter);
  }, [attempt, activeScope]);

  const [losViewTab, setLosViewTab] = useState<'WEAK' | 'ALL'>('WEAK');
  const [losSelectedTopic, setLosSelectedTopic] = useState<string>('ALL');
  const [losSearchQuery, setLosSearchQuery] = useState<string>('');
  const [losListLimit, setLosListLimit] = useState<15 | 25 | 'ALL'>(15);
  const [losMinQuestions, setLosMinQuestions] = useState<number>(1);

  const displayedLOS = useMemo(() => {
    let list = losViewTab === 'WEAK' ? losAnalysis.weakLOS : losAnalysis.allTestedLOS;

    if (losSelectedTopic !== 'ALL') {
      list = list.filter(item => item.los.topic === losSelectedTopic);
    }

    if (losMinQuestions > 1) {
      list = list.filter(item => item.total >= losMinQuestions);
    }

    if (losSearchQuery.trim()) {
      const q = losSearchQuery.toLowerCase().trim();
      list = list.filter(item =>
        item.los.id.toLowerCase().includes(q) ||
        item.los.title.toLowerCase().includes(q) ||
        item.los.topic.toLowerCase().includes(q) ||
        item.los.chapter.toLowerCase().includes(q)
      );
    }

    // Strictly descending error ratio
    list = [...list].sort((a, b) => {
      if (b.errorRatio !== a.errorRatio) return b.errorRatio - a.errorRatio;
      if (b.incorrect !== a.incorrect) return b.incorrect - a.incorrect;
      if (b.total !== a.total) return b.total - a.total;
      return a.los.number - b.los.number;
    });

    if (losListLimit !== 'ALL') {
      list = list.slice(0, losListLimit);
    }

    return list;
  }, [losAnalysis, losViewTab, losSelectedTopic, losSearchQuery, losMinQuestions, losListLimit]);

  const handleReviewWithScope = () => {
    const filter = activeScope === 'SESSION_1' ? 1 : activeScope === 'SESSION_2' ? 2 : 'ALL';
    onReviewQuestions(filter);
  };

  const handleReviewQuestionNumber = (qNumber: number) => {
    const qIndex = Math.max(0, qNumber - 1);
    const filter = activeScope === 'SESSION_1' ? 1 : activeScope === 'SESSION_2' ? 2 : 'ALL';
    onReviewQuestions(filter, qIndex);
  };

  return (
    <div className="min-h-screen bg-slate-50 py-8 px-4 sm:px-6 lg:px-8 text-slate-900">
      <div className="mx-auto max-w-5xl space-y-6">
        {/* Top Header Card */}
        <div className="rounded-xl border border-slate-300 bg-white p-6 shadow-sm md:p-8">
          <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 border-b border-slate-200 pb-6">
            <div>
              <div className="flex items-center space-x-2">
                <span className="text-xs font-bold uppercase tracking-wider text-slate-500">
                  Performance Evaluation & Diagnostic Report
                </span>
                {isDualSession && (
                  <span className="inline-flex items-center space-x-1 rounded-full bg-blue-100 px-2.5 py-0.5 text-[10px] font-bold text-blue-800 border border-blue-200">
                    <Layers className="w-3 h-3 text-blue-600" />
                    <span>Collective Dual-Session CBT</span>
                  </span>
                )}
              </div>
              <h1 className="text-2xl font-bold tracking-tight text-slate-900 sm:text-3xl mt-1">
                {attempt.name || 'MOCK EXAM RESULTS'}
              </h1>
              <p className="text-xs text-slate-500 mt-0.5">
                Completed on {new Date(attempt.completedAt).toLocaleDateString()} at{' '}
                {new Date(attempt.completedAt).toLocaleTimeString()}
              </p>
            </div>

            {/* Print & Action Controls */}
            <div className="flex items-center space-x-2.5 no-print">
              <button
                onClick={handlePrint}
                className="flex items-center space-x-1.5 rounded-lg border border-slate-300 bg-white px-3.5 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 shadow-2xs"
              >
                <Printer className="w-4 h-4 text-slate-500" />
                <span>Print Report</span>
              </button>
              <button
                onClick={handleReviewWithScope}
                className="flex items-center space-x-1.5 rounded-lg bg-blue-600 px-4 py-2 text-xs font-bold text-white hover:bg-blue-700 shadow-sm"
              >
                <BookOpen className="w-4 h-4" />
                <span>
                  {activeScope === 'SESSION_1'
                    ? 'Review Session 1'
                    : activeScope === 'SESSION_2'
                    ? 'Review Session 2'
                    : 'Review All 180 Qs'}
                </span>
              </button>
            </div>
          </div>

          {/* Dual Session Analysis Scope Tabs (Prompt: Collective Analysis of Both Sessions) */}
          {isDualSession && (
            <div className="my-5 flex flex-wrap items-center justify-between gap-3 p-1.5 bg-slate-100 rounded-2xl border border-slate-200">
              <div className="flex flex-wrap items-center gap-1.5">
                <button
                  onClick={() => setActiveScope('COLLECTIVE')}
                  className={`flex items-center space-x-2 px-4 py-2 rounded-xl text-xs font-bold transition-all ${
                    activeScope === 'COLLECTIVE'
                      ? 'bg-blue-600 text-white shadow-xs'
                      : 'text-slate-700 hover:bg-white hover:text-slate-900'
                  }`}
                >
                  <Layers className="w-3.5 h-3.5" />
                  <span>Collective Analysis (Both Sessions — 180 Qs)</span>
                </button>

                <button
                  onClick={() => setActiveScope('SESSION_1')}
                  className={`flex items-center space-x-2 px-4 py-2 rounded-xl text-xs font-bold transition-all ${
                    activeScope === 'SESSION_1'
                      ? 'bg-blue-600 text-white shadow-xs'
                      : 'text-slate-700 hover:bg-white hover:text-slate-900'
                  }`}
                >
                  <Clock className="w-3.5 h-3.5" />
                  <span>Session 1 — Morning (90 Qs)</span>
                </button>

                <button
                  onClick={() => setActiveScope('SESSION_2')}
                  className={`flex items-center space-x-2 px-4 py-2 rounded-xl text-xs font-bold transition-all ${
                    activeScope === 'SESSION_2'
                      ? 'bg-blue-600 text-white shadow-xs'
                      : 'text-slate-700 hover:bg-white hover:text-slate-900'
                  }`}
                >
                  <Clock className="w-3.5 h-3.5" />
                  <span>Session 2 — Afternoon (90 Qs)</span>
                </button>
              </div>

              <div className="text-[11px] font-semibold text-slate-500 px-3 hidden lg:block font-mono">
                Scope: {activeScope === 'COLLECTIVE' ? 'Dual-Session Aggregated' : activeScope === 'SESSION_1' ? 'Morning 90 Qs' : 'Afternoon 90 Qs'}
              </div>
            </div>
          )}

          {/* Dual-Session Collective Comparative Matrix Card */}
          {isDualSession && (
            <div className="my-5 rounded-2xl border border-blue-200 bg-gradient-to-r from-blue-50/70 via-indigo-50/40 to-slate-50 p-5 shadow-xs">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-blue-200/80 pb-3 mb-4">
                <div className="flex items-center space-x-2">
                  <Scale className="w-4 h-4 text-blue-700" />
                  <h2 className="text-sm font-bold text-slate-900 uppercase tracking-wide">
                    Dual-Session Balance & Collective Comparison
                  </h2>
                </div>
                <div className="flex items-center space-x-2 text-xs">
                  <span className="text-slate-600">Session Variance:</span>
                  <span className={`font-mono font-bold px-2 py-0.5 rounded text-[11px] ${
                    Math.abs(Number(sessionDelta)) <= 5
                      ? 'bg-emerald-100 text-emerald-800'
                      : 'bg-amber-100 text-amber-800'
                  }`}>
                    {Number(sessionDelta) >= 0 ? `+${sessionDelta}% Morning` : `${sessionDelta}% Afternoon`}
                  </span>
                </div>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                {/* Session 1 (Morning) Comparative Tile */}
                <div
                  onClick={() => setActiveScope('SESSION_1')}
                  className={`rounded-xl border p-4 cursor-pointer transition-all ${
                    activeScope === 'SESSION_1'
                      ? 'border-blue-600 bg-white ring-2 ring-blue-500 shadow-xs'
                      : 'border-slate-200 bg-white/80 hover:bg-white hover:border-slate-300'
                  }`}
                >
                  <div className="flex items-center justify-between mb-1.5">
                    <span className="text-xs font-bold text-slate-700 uppercase tracking-wider">
                      Session 1 (Morning)
                    </span>
                    <span className={`rounded-full px-2 py-0.5 text-[10px] font-bold border ${
                      s1Pass ? 'bg-emerald-100 text-emerald-800 border-emerald-300' : 'bg-amber-100 text-amber-800 border-amber-300'
                    }`}>
                      {s1Pass ? 'Above MPS' : 'Below MPS'}
                    </span>
                  </div>
                  <div className="text-3xl font-extrabold font-mono text-slate-900">
                    {result.session1.scorePercent}%
                  </div>
                  <div className="text-xs text-slate-600 mt-1">
                    <strong className="text-slate-800 font-mono">{result.session1.correct}</strong> of {result.session1.total} Correct
                  </div>
                  <div className="mt-3 pt-2.5 border-t border-slate-100 flex items-center justify-between text-[11px] text-slate-500">
                    <span>Time: {formatSecs(result.session1.timeSpentSec)}</span>
                    <span>Pace: {s1Pace}s/Q</span>
                  </div>
                  <div className="mt-2 text-[10px] text-slate-400 truncate">
                    Ethics • Quant • Econ • FSA • Corp Fin
                  </div>
                </div>

                {/* Session 2 (Afternoon) Comparative Tile */}
                <div
                  onClick={() => setActiveScope('SESSION_2')}
                  className={`rounded-xl border p-4 cursor-pointer transition-all ${
                    activeScope === 'SESSION_2'
                      ? 'border-blue-600 bg-white ring-2 ring-blue-500 shadow-xs'
                      : 'border-slate-200 bg-white/80 hover:bg-white hover:border-slate-300'
                  }`}
                >
                  <div className="flex items-center justify-between mb-1.5">
                    <span className="text-xs font-bold text-slate-700 uppercase tracking-wider">
                      Session 2 (Afternoon)
                    </span>
                    <span className={`rounded-full px-2 py-0.5 text-[10px] font-bold border ${
                      s2Pass ? 'bg-emerald-100 text-emerald-800 border-emerald-300' : 'bg-amber-100 text-amber-800 border-amber-300'
                    }`}>
                      {s2Pass ? 'Above MPS' : 'Below MPS'}
                    </span>
                  </div>
                  <div className="text-3xl font-extrabold font-mono text-slate-900">
                    {result.session2.scorePercent}%
                  </div>
                  <div className="text-xs text-slate-600 mt-1">
                    <strong className="text-slate-800 font-mono">{result.session2.correct}</strong> of {result.session2.total} Correct
                  </div>
                  <div className="mt-3 pt-2.5 border-t border-slate-100 flex items-center justify-between text-[11px] text-slate-500">
                    <span>Time: {formatSecs(result.session2.timeSpentSec)}</span>
                    <span>Pace: {s2Pace}s/Q</span>
                  </div>
                  <div className="mt-2 text-[10px] text-slate-400 truncate">
                    Equities • Fixed Income • Derivs • AI • Portfolio
                  </div>
                </div>

                {/* Collective Combined Summary Tile */}
                <div
                  onClick={() => setActiveScope('COLLECTIVE')}
                  className={`rounded-xl border p-4 cursor-pointer transition-all ${
                    activeScope === 'COLLECTIVE'
                      ? 'border-blue-600 bg-slate-900 text-white ring-2 ring-blue-500 shadow-md'
                      : 'border-slate-300 bg-slate-800 text-white hover:bg-slate-900'
                  }`}
                >
                  <div className="flex items-center justify-between mb-1.5">
                    <span className="text-xs font-bold text-blue-300 uppercase tracking-wider">
                      Combined (Collective)
                    </span>
                    <span className={`rounded-full px-2 py-0.5 text-[10px] font-bold border ${
                      overallPass ? 'bg-emerald-950 text-emerald-300 border-emerald-700' : 'bg-amber-950 text-amber-300 border-amber-700'
                    }`}>
                      {overallPass ? 'Pass Projected' : 'MPS Review'}
                    </span>
                  </div>
                  <div className="text-3xl font-extrabold font-mono text-blue-400">
                    {result.overall.scorePercent}%
                  </div>
                  <div className="text-xs text-slate-300 mt-1">
                    <strong className="text-white font-mono">{result.overall.correct}</strong> of {result.overall.total} Total Correct
                  </div>
                  <div className="mt-3 pt-2.5 border-t border-slate-700 flex items-center justify-between text-[11px] text-slate-400">
                    <span>Total: {formatSecs(result.overall.timeSpentSec)}</span>
                    <span>Avg: {overallPace}s/Q</span>
                  </div>
                  <div className="mt-2 text-[10px] text-slate-400 truncate">
                    All 10 Topics • 100% Curriculum Scope
                  </div>
                </div>
              </div>
            </div>
          )}

          {/* Hero Score Section (Dynamically Updates based on Selected Scope) */}
          <div className="my-6 grid grid-cols-1 md:grid-cols-3 gap-6 items-center">
            {/* Active Scope Score Card */}
            <div className="flex flex-col items-center justify-center rounded-2xl bg-slate-900 p-6 text-white text-center shadow-md">
              <div className="text-xs uppercase font-bold tracking-widest text-slate-400">
                {activeMetrics.scopeLabel}
              </div>
              <div className="my-2 text-5xl font-extrabold font-mono tracking-tight text-blue-400">
                {activeMetrics.scorePercent}%
              </div>
              <div className="text-sm font-semibold text-slate-300">
                <span className="text-white font-bold font-mono">{activeMetrics.correct}</span> / {activeMetrics.total} Correct
              </div>
              <div className="mt-3">
                <span className={`inline-flex items-center rounded-full px-3 py-0.5 text-xs font-bold border ${getClassificationBadge(activeMetrics.classification)}`}>
                  {activeMetrics.classification}
                </span>
              </div>
            </div>

            {/* Session 1 vs Session 2 Cards (Dual Session) or Topic / Pace Cards (Single Session / Topic Mock) */}
            {isDualSession ? (
              <div className="col-span-2 grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div className={`rounded-xl border p-4 transition-all ${activeScope === 'SESSION_1' ? 'border-blue-500 bg-blue-50/40 ring-1 ring-blue-500' : 'border-slate-200 bg-slate-50'}`}>
                  <div className="text-xs font-bold uppercase tracking-wider text-slate-500 flex justify-between items-center">
                    <span>Session 1 (Morning)</span>
                    <span className="font-mono text-slate-700 font-bold">{result.session1.scorePercent}%</span>
                  </div>
                  <div className="mt-2 text-2xl font-bold font-mono text-slate-800">
                    {result.session1.correct} <span className="text-sm font-normal text-slate-500">/ {result.session1.total}</span>
                  </div>
                  <div className="mt-2 text-xs text-slate-600 space-y-1">
                    <div className="flex justify-between">
                      <span>Attempted:</span>
                      <span className="font-semibold">{result.session1.attempted}</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Time Spent:</span>
                      <span className="font-semibold">{formatSecs(result.session1.timeSpentSec)}</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Avg Pace / Q:</span>
                      <span className="font-semibold font-mono">{s1Pace}s</span>
                    </div>
                  </div>
                </div>

                <div className={`rounded-xl border p-4 transition-all ${activeScope === 'SESSION_2' ? 'border-blue-500 bg-blue-50/40 ring-1 ring-blue-500' : 'border-slate-200 bg-slate-50'}`}>
                  <div className="text-xs font-bold uppercase tracking-wider text-slate-500 flex justify-between items-center">
                    <span>Session 2 (Afternoon)</span>
                    <span className="font-mono text-slate-700 font-bold">{result.session2.scorePercent}%</span>
                  </div>
                  <div className="mt-2 text-2xl font-bold font-mono text-slate-800">
                    {result.session2.correct} <span className="text-sm font-normal text-slate-500">/ {result.session2.total}</span>
                  </div>
                  <div className="mt-2 text-xs text-slate-600 space-y-1">
                    <div className="flex justify-between">
                      <span>Attempted:</span>
                      <span className="font-semibold">{result.session2.attempted}</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Time Spent:</span>
                      <span className="font-semibold">{formatSecs(result.session2.timeSpentSec)}</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Avg Pace / Q:</span>
                      <span className="font-semibold font-mono">{s2Pace}s</span>
                    </div>
                  </div>
                </div>
              </div>
            ) : (
              <div className="col-span-2 grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div className="rounded-xl border border-blue-200 bg-blue-50/30 p-4">
                  <div className="text-xs font-bold uppercase tracking-wider text-slate-500 flex justify-between items-center">
                    <span>Topic Assessment Scope</span>
                    <span className="font-mono text-blue-700 font-bold">{attempt.config.topicName || 'Single Session'}</span>
                  </div>
                  <div className="mt-2 text-2xl font-bold font-mono text-slate-800">
                    {result.overall.correct} <span className="text-sm font-normal text-slate-500">/ {result.overall.total} Correct</span>
                  </div>
                  <div className="mt-2 text-xs text-slate-600 space-y-1">
                    <div className="flex justify-between">
                      <span>Accuracy Rate:</span>
                      <span className="font-bold text-slate-800">{result.overall.scorePercent}%</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Attempted Questions:</span>
                      <span className="font-semibold">{result.overall.attempted} of {result.overall.total}</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Unanswered:</span>
                      <span className="font-semibold">{result.overall.unanswered}</span>
                    </div>
                  </div>
                </div>

                <div className="rounded-xl border border-slate-200 bg-slate-50 p-4">
                  <div className="text-xs font-bold uppercase tracking-wider text-slate-500 flex justify-between items-center">
                    <span>Timing & Pace</span>
                    <span className="font-mono text-slate-700 font-bold">{overallPace}s / Q</span>
                  </div>
                  <div className="mt-2 text-2xl font-bold font-mono text-slate-800">
                    {formatSecs(result.overall.timeSpentSec)} <span className="text-sm font-normal text-slate-500">Total Time</span>
                  </div>
                  <div className="mt-2 text-xs text-slate-600 space-y-1">
                    <div className="flex justify-between">
                      <span>Target Pace:</span>
                      <span className="font-semibold">90s / question</span>
                    </div>
                    <div className="flex justify-between">
                      <span>Pace Status:</span>
                      <span className={`font-semibold ${overallPace <= 90 ? 'text-emerald-700' : 'text-amber-700'}`}>
                        {overallPace <= 90 ? 'Exam Ready Pace' : 'Pace Needs Adjustment'}
                      </span>
                    </div>
                    <div className="flex justify-between">
                      <span>Exam Realism:</span>
                      <span className="font-semibold capitalize">{attempt.config.realism || 'Strict CBT'}</span>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Metric Summary Cards (Reflects Active Scope) */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 text-center border-t border-slate-200 pt-6">
            <div className="rounded-xl border border-emerald-200 bg-emerald-50/50 p-3">
              <div className="text-xl font-bold font-mono text-emerald-800">{activeMetrics.correct}</div>
              <div className="text-xs font-semibold text-emerald-600">Correct</div>
            </div>
            <div className="rounded-xl border border-rose-200 bg-rose-50/50 p-3">
              <div className="text-xl font-bold font-mono text-rose-800">{activeMetrics.incorrect}</div>
              <div className="text-xs font-semibold text-rose-600">Incorrect</div>
            </div>
            <div className="rounded-xl border border-amber-200 bg-amber-50/50 p-3">
              <div className="text-xl font-bold font-mono text-amber-800">{activeMetrics.unanswered}</div>
              <div className="text-xs font-semibold text-amber-600">Unanswered</div>
            </div>
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-3">
              <div className="text-xl font-bold font-mono text-slate-800">{activeMetrics.avgTimePerQuestionSec}s</div>
              <div className="text-xs font-semibold text-slate-600">Avg Time / Q</div>
            </div>
          </div>

          {/* Mandatory CFA Disclaimer (Prompt #33) */}
          <div className="mt-6 rounded-lg border border-slate-200 bg-slate-100/80 p-3.5 text-xs text-slate-600 leading-relaxed">
            <strong>Disclaimer:</strong> This simulator score is for practice purposes only and does not represent an official CFA Institute result or predict the official minimum passing score (MPS). Performance classifications are simulator guidance only.
          </div>
        </div>

        {/* Weakness Analysis & Strengths (Filtered by Active Scope) */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Areas to Review */}
          <div className="rounded-xl border border-rose-200 bg-white p-6 shadow-xs">
            <div className="flex items-center space-x-2 text-rose-800 font-bold text-sm mb-3">
              <AlertTriangle className="w-4 h-4 text-rose-600" />
              <h2 className="uppercase tracking-wider">
                Priority Areas to Review ({activeScope === 'COLLECTIVE' ? 'All Sessions' : activeScope === 'SESSION_1' ? 'Session 1' : 'Session 2'})
              </h2>
            </div>
            <p className="text-xs text-slate-600 mb-3">
              Topics where your accuracy was lowest. Focus your remaining study time on these concepts:
            </p>
            {filteredWeakest.length === 0 ? (
              <div className="rounded-lg bg-emerald-50 p-3 text-xs text-emerald-800 border border-emerald-200 font-medium">
                No major weak areas identified in this scope (all topics score above 70%).
              </div>
            ) : (
              <div className="space-y-2">
                {filteredWeakest.map((topicName, idx) => {
                  const metric = result.topicPerformance[topicName];
                  return (
                    <div key={idx} className="flex items-center justify-between rounded-lg bg-rose-50/70 p-3 border border-rose-100">
                      <div>
                        <div className="text-xs font-bold text-slate-900">{idx + 1}. {topicName}</div>
                        <div className="text-[11px] text-slate-500 font-mono">
                          {metric?.correct ?? 0} of {metric?.total ?? 0} Correct • Avg {metric?.avgTimeSec ?? 0}s/Q
                        </div>
                      </div>
                      <span className="text-sm font-bold font-mono text-rose-700">
                        {metric?.scorePercent ?? 0}%
                      </span>
                    </div>
                  );
                })}
              </div>
            )}
          </div>

          {/* Strong Areas */}
          <div className="rounded-xl border border-emerald-200 bg-white p-6 shadow-xs">
            <div className="flex items-center space-x-2 text-emerald-800 font-bold text-sm mb-3">
              <ShieldCheck className="w-4 h-4 text-emerald-600" />
              <h2 className="uppercase tracking-wider">
                Strong Areas Demonstrated ({activeScope === 'COLLECTIVE' ? 'All Sessions' : activeScope === 'SESSION_1' ? 'Session 1' : 'Session 2'})
              </h2>
            </div>
            <p className="text-xs text-slate-600 mb-3">
              Topics where you performed consistently well:
            </p>
            {filteredStrongest.length === 0 ? (
              <div className="rounded-lg bg-slate-50 p-3 text-xs text-slate-600 border border-slate-200 font-medium">
                Keep practicing to achieve strong 70%+ scores across topics.
              </div>
            ) : (
              <div className="space-y-2">
                {filteredStrongest.map((topicName, idx) => {
                  const metric = result.topicPerformance[topicName];
                  return (
                    <div key={idx} className="flex items-center justify-between rounded-lg bg-emerald-50/70 p-3 border border-emerald-100">
                      <div>
                        <div className="text-xs font-bold text-slate-900">{idx + 1}. {topicName}</div>
                        <div className="text-[11px] text-slate-500 font-mono">
                          {metric?.correct ?? 0} of {metric?.total ?? 0} Correct • Avg {metric?.avgTimeSec ?? 0}s/Q
                        </div>
                      </div>
                      <span className="text-sm font-bold font-mono text-emerald-700">
                        {metric?.scorePercent ?? 0}%
                      </span>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        </div>

        {/* Topic Performance Visual Table & Bar Charts */}
        <div className="rounded-xl border border-slate-300 bg-white p-6 shadow-xs">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between border-b border-slate-200 pb-3 mb-4 gap-2">
            <div className="flex items-center space-x-2">
              <BarChart3 className="w-5 h-5 text-blue-600" />
              <h2 className="text-base font-bold text-slate-900">
                {activeScope === 'COLLECTIVE'
                  ? 'Collective Topic-by-Topic Performance Breakdown (All 10 Topics)'
                  : activeScope === 'SESSION_1'
                  ? 'Session 1 Topic Breakdown (Morning Topics)'
                  : 'Session 2 Topic Breakdown (Afternoon Topics)'}
              </h2>
            </div>
            <span className="text-xs text-slate-500 font-mono">
              Showing {filteredTopics.length} Topics
            </span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm text-slate-800">
              <thead className="border-b border-slate-200 bg-slate-50 text-xs font-semibold text-slate-600">
                <tr>
                  <th className="px-3 py-2.5">Topic</th>
                  <th className="px-3 py-2.5 text-center">Session</th>
                  <th className="px-3 py-2.5 text-center">Questions</th>
                  <th className="px-3 py-2.5 text-center">Correct</th>
                  <th className="px-3 py-2.5 text-center">Avg Time</th>
                  <th className="px-3 py-2.5 text-center">Score %</th>
                  <th className="px-3 py-2.5">Visual Accuracy</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 text-xs">
                {filteredTopics.map((item, idx) => (
                  <tr key={idx} className="hover:bg-slate-50/75">
                    <td className="px-3 py-3 font-semibold text-slate-900">{item.topic}</td>
                    <td className="px-3 py-3 text-center">
                      <span className={`inline-block font-mono text-[10px] font-bold px-1.5 py-0.5 rounded ${
                        item.session === 1 ? 'bg-blue-100 text-blue-800' : 'bg-indigo-100 text-indigo-800'
                      }`}>
                        S{item.session}
                      </span>
                    </td>
                    <td className="px-3 py-3 text-center font-mono font-medium">{item.total}</td>
                    <td className="px-3 py-3 text-center font-mono font-bold">{item.correct}</td>
                    <td className="px-3 py-3 text-center font-mono text-slate-600">{item.avgTimeSec}s</td>
                    <td className="px-3 py-3 text-center font-mono font-bold">
                      <span className={`rounded px-1.5 py-0.5 ${
                        item.scorePercent >= 70 ? 'text-emerald-700 bg-emerald-50' : 'text-rose-700 bg-rose-50'
                      }`}>
                        {item.scorePercent}%
                      </span>
                    </td>
                    <td className="px-3 py-3 w-40">
                      <div className="h-2.5 w-full rounded-full bg-slate-100 overflow-hidden">
                        <div
                          className={`h-full rounded-full ${
                            item.scorePercent >= 80
                              ? 'bg-emerald-500'
                              : item.scorePercent >= 70
                              ? 'bg-blue-500'
                              : item.scorePercent >= 60
                              ? 'bg-amber-500'
                              : 'bg-rose-500'
                          }`}
                          style={{ width: `${item.scorePercent}%` }}
                        />
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Schweser Secret Sauce 93 LOS Curriculum Diagnostic Breakdown */}
        <div className="rounded-xl border border-indigo-200 bg-white p-6 shadow-sm">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between border-b border-indigo-100 pb-4 mb-5 gap-3">
            <div>
              <div className="flex items-center space-x-2">
                <Bookmark className="w-5 h-5 text-indigo-600" />
                <h2 className="text-base font-bold text-slate-900">
                  Schweser Secret Sauce (93 Lessons) CBT Diagnostic & Weakness Report
                </h2>
                <span className="rounded-full bg-indigo-100 text-indigo-800 text-[10px] font-bold px-2 py-0.5 border border-indigo-200">
                  93 Official Modules
                </span>
              </div>
              <p className="text-xs text-slate-500 mt-1">
                Pinpoints the exact Schweser Secret Sauce curriculum lessons tested in this mock, highlights your weak areas (&lt;70% accuracy), and provides direct page references to the official Secret Sauce book.
              </p>
            </div>

            <a
              href="/Secret_Sauce_2025.pdf"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center space-x-1.5 rounded-lg border border-indigo-200 bg-indigo-50 px-3 py-1.5 text-xs font-bold text-indigo-700 hover:bg-indigo-100 transition-colors shrink-0 shadow-2xs"
              title="Open full 252-page Schweser Secret Sauce book"
            >
              <BookOpen className="w-3.5 h-3.5" />
              <span>Open Secret Sauce (PDF)</span>
              <ExternalLink className="w-3 h-3" />
            </a>
          </div>

          {/* Quick LOS Metric Badges */}
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-5">
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-3 text-center">
              <div className="text-xl font-bold font-mono text-slate-900">{losAnalysis.totalTestedLOS}</div>
              <div className="text-[11px] font-semibold text-slate-500">Lessons Tested</div>
            </div>
            <div className="rounded-xl border border-rose-200 bg-rose-50/70 p-3 text-center">
              <div className="text-xl font-bold font-mono text-rose-700">{losAnalysis.weakLOSCount}</div>
              <div className="text-[11px] font-semibold text-rose-700">Weak Lessons (&lt;70%)</div>
            </div>
            <div className="rounded-xl border border-emerald-200 bg-emerald-50/70 p-3 text-center">
              <div className="text-xl font-bold font-mono text-emerald-700">{losAnalysis.strongLOSCount}</div>
              <div className="text-[11px] font-semibold text-emerald-700">Strong Lessons (≥70%)</div>
            </div>
            <div className="rounded-xl border border-indigo-200 bg-indigo-50/70 p-3 text-center">
              <div className="text-xl font-bold font-mono text-indigo-700">
                {losAnalysis.totalTestedLOS > 0 ? Math.round(((losAnalysis.strongLOSCount) / losAnalysis.totalTestedLOS) * 100) : 0}%
              </div>
              <div className="text-[11px] font-semibold text-indigo-700">Lesson Mastery Rate</div>
            </div>
          </div>

          {/* Controls: Tabs, Limit Pills, Min Questions, Topic Dropdown, Search */}
          <div className="space-y-2 mb-4 p-2.5 bg-slate-50 rounded-xl border border-slate-200">
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-2.5">
              {/* View Filter Tabs */}
              <div className="flex items-center space-x-1.5">
                <button
                  onClick={() => setLosViewTab('WEAK')}
                  className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                    losViewTab === 'WEAK'
                      ? 'bg-rose-600 text-white shadow-xs'
                      : 'text-slate-600 hover:bg-white hover:text-slate-900'
                  }`}
                >
                  Weak Lessons Needing Review ({losAnalysis.weakLOSCount})
                </button>
                <button
                  onClick={() => setLosViewTab('ALL')}
                  className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                    losViewTab === 'ALL'
                      ? 'bg-blue-600 text-white shadow-xs'
                      : 'text-slate-600 hover:bg-white hover:text-slate-900'
                  }`}
                >
                  All Tested Lessons ({losAnalysis.totalTestedLOS})
                </button>
              </div>

              {/* Top 15 / Top 25 / All Limit Selector */}
              <div className="flex items-center space-x-1">
                <span className="text-[11px] font-semibold text-slate-500 mr-1 hidden sm:inline">
                  Display Limit:
                </span>
                <button
                  onClick={() => setLosListLimit(15)}
                  className={`px-2.5 py-1 rounded-md text-xs font-bold transition-all cursor-pointer ${
                    losListLimit === 15
                      ? 'bg-slate-900 text-white shadow-2xs'
                      : 'bg-white border border-slate-300 text-slate-700 hover:bg-slate-100'
                  }`}
                  title="Show Top 15 highest error rate lessons"
                >
                  Top 15
                </button>
                <button
                  onClick={() => setLosListLimit(25)}
                  className={`px-2.5 py-1 rounded-md text-xs font-bold transition-all cursor-pointer ${
                    losListLimit === 25
                      ? 'bg-slate-900 text-white shadow-2xs'
                      : 'bg-white border border-slate-300 text-slate-700 hover:bg-slate-100'
                  }`}
                  title="Show Top 25 highest error rate lessons"
                >
                  Top 25
                </button>
                <button
                  onClick={() => setLosListLimit('ALL')}
                  className={`px-2.5 py-1 rounded-md text-xs font-bold transition-all cursor-pointer ${
                    losListLimit === 'ALL'
                      ? 'bg-slate-900 text-white shadow-2xs'
                      : 'bg-white border border-slate-300 text-slate-700 hover:bg-slate-100'
                  }`}
                >
                  All ({displayedLOS.length})
                </button>
              </div>
            </div>

            {/* Filter by Sample Size, CFA Topic and Search */}
            <div className="flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-2 pt-1 border-t border-slate-200/80">
              <div className="flex flex-wrap items-center gap-2">
                <div className="flex items-center space-x-1">
                  <span className="text-[11px] font-medium text-slate-500">Sample Size:</span>
                  <select
                    value={losMinQuestions}
                    onChange={(e) => setLosMinQuestions(Number(e.target.value))}
                    className="rounded-lg border border-slate-300 bg-white px-2 py-1 text-xs font-medium text-slate-700 focus:border-blue-500 focus:outline-none"
                    title="Filter lessons tested with a respectably good number of questions"
                  >
                    <option value={1}>All Sample Sizes (≥1 Q)</option>
                    <option value={2}>Min 2 Questions Tested</option>
                    <option value={3}>Min 3 Questions Tested</option>
                    <option value={5}>Min 5 Questions Tested</option>
                  </select>
                </div>

                <select
                  value={losSelectedTopic}
                  onChange={(e) => setLosSelectedTopic(e.target.value)}
                  className="rounded-lg border border-slate-300 bg-white px-2.5 py-1 text-xs font-medium text-slate-700 focus:border-blue-500 focus:outline-none"
                >
                  <option value="ALL">All 10 CFA Topics</option>
                  {Object.keys(losAnalysis.byTopic).map(topic => (
                    <option key={topic} value={topic}>
                      {topic} ({losAnalysis.byTopic[topic as CFATopic]?.allLOS?.length || 0})
                    </option>
                  ))}
                </select>
              </div>

              <div className="relative">
                <Search className="w-3.5 h-3.5 text-slate-400 absolute left-2.5 top-1/2 -translate-y-1/2" />
                <input
                  type="text"
                  placeholder="Search LOS or title..."
                  value={losSearchQuery}
                  onChange={(e) => setLosSearchQuery(e.target.value)}
                  className="w-full sm:w-44 rounded-lg border border-slate-300 bg-white pl-8 pr-3 py-1 text-xs text-slate-900 placeholder-slate-400 focus:border-blue-500 focus:outline-none"
                />
              </div>
            </div>
          </div>

          {/* List of Evaluated LOS */}
          {displayedLOS.length === 0 ? (
            <div className="rounded-xl border border-emerald-200 bg-emerald-50/70 p-6 text-center text-xs text-emerald-800 font-medium">
              <CheckCircle2 className="w-6 h-6 text-emerald-600 mx-auto mb-1.5" />
              <span>
                {losViewTab === 'WEAK'
                  ? 'Outstanding! No weak lessons detected under this filter. All tested lessons scored 70% or higher.'
                  : 'No lessons matched your search criteria.'}
              </span>
            </div>
          ) : (
            <div className="space-y-3">
              {displayedLOS.map((item, index) => (
                <div
                  key={item.los.id}
                  className={`rounded-xl border p-4 transition-all ${
                    item.isWeak
                      ? 'border-rose-200 bg-rose-50/30 hover:bg-rose-50/60'
                      : 'border-slate-200 bg-white hover:bg-slate-50/60'
                  }`}
                >
                  <div className="flex flex-col md:flex-row md:items-center justify-between gap-3">
                    {/* Left: Code, Topic, Title, Secret Sauce Page */}
                    <div className="space-y-1">
                      <div className="flex flex-wrap items-center gap-2">
                        {/* Explicit Rank Number */}
                        <span className="font-mono text-[10px] font-bold px-1.5 py-0.5 rounded bg-slate-900 text-white shadow-2xs">
                          #{index + 1}
                        </span>
                        <span className="font-mono text-[11px] font-bold px-2 py-0.5 rounded bg-indigo-100 text-indigo-900 border border-indigo-200">
                          {item.los.id}
                        </span>
                        <span className="text-[11px] font-semibold text-slate-600 rounded bg-slate-100 px-2 py-0.5 border border-slate-200">
                          {item.los.topic}
                        </span>
                        <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full border ${
                          item.errorPercent >= 70
                            ? 'bg-rose-100 text-rose-800 border-rose-300'
                            : item.errorPercent > 30
                            ? 'bg-amber-100 text-amber-800 border-amber-300'
                            : 'bg-emerald-100 text-emerald-800 border-emerald-300'
                        }`}>
                          {item.errorPercent}% Error Rate
                        </span>
                        <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${
                          item.scorePercent >= 80
                            ? 'bg-emerald-100 text-emerald-800 border border-emerald-200'
                            : item.scorePercent >= 70
                            ? 'bg-blue-100 text-blue-800 border border-blue-200'
                            : 'bg-rose-100 text-rose-800 border border-rose-200'
                        }`}>
                          {item.scorePercent >= 80 ? 'Mastered (80%+)' : item.scorePercent >= 70 ? 'Competent (70%+)' : 'Needs Thorough Study (<70%)'}
                        </span>
                      </div>

                      <h3 className="text-sm font-bold text-slate-900">
                        {item.los.title}
                      </h3>

                      <div className="text-[11px] text-slate-500 flex items-center space-x-1.5">
                        <span>{item.los.chapter}</span>
                        <span>•</span>
                        <span className="font-semibold text-indigo-700">Secret Sauce p. {item.los.page}</span>
                      </div>
                    </div>

                    {/* Right: Score, Missed Qs & Action Button */}
                    <div className="flex flex-col sm:flex-row sm:items-center gap-3 shrink-0">
                      {/* Score metrics */}
                      <div className="text-right sm:min-w-[120px]">
                        <div className="flex items-center justify-end space-x-2">
                          <span className="text-xs font-mono font-medium text-slate-500">
                            {item.correct}/{item.total} Correct
                          </span>
                          <span className={`text-sm font-bold font-mono ${
                            item.scorePercent >= 70 ? 'text-emerald-700' : 'text-rose-700'
                          }`}>
                            {item.scorePercent}%
                          </span>
                        </div>
                        {/* Progress bar */}
                        <div className="h-1.5 w-28 bg-slate-200 rounded-full overflow-hidden mt-1 ml-auto">
                          <div
                            className={`h-full rounded-full ${
                              item.scorePercent >= 80
                                ? 'bg-emerald-500'
                                : item.scorePercent >= 70
                                ? 'bg-blue-500'
                                : 'bg-rose-500'
                            }`}
                            style={{ width: `${item.scorePercent}%` }}
                          />
                        </div>
                      </div>

                      {/* Study in Secret Sauce CTA */}
                      <a
                        href={`/Secret_Sauce_2025.pdf#page=${item.los.page}`}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center justify-center space-x-1 rounded-lg border border-indigo-300 bg-indigo-50 hover:bg-indigo-100 px-3 py-1.5 text-xs font-bold text-indigo-800 transition-colors shadow-2xs shrink-0"
                        title={`Open Schweser Secret Sauce book at page ${item.los.page}`}
                      >
                        <BookOpen className="w-3.5 h-3.5 text-indigo-600" />
                        <span>Study in Secret Sauce (p. {item.los.page})</span>
                        <ExternalLink className="w-3 h-3 text-indigo-400" />
                      </a>
                    </div>
                  </div>

                  {/* Missed questions pills if any */}
                  {item.missedQuestionNumbers.length > 0 && (
                    <div className="mt-2.5 pt-2 border-t border-slate-100 flex flex-wrap items-center gap-1.5 text-xs">
                      <span className="text-[11px] font-semibold text-rose-700">Missed Questions in this Exam:</span>
                      {item.missedQuestionNumbers.map((qNum) => (
                        <button
                          key={qNum}
                          onClick={() => handleReviewQuestionNumber(qNum)}
                          className="rounded-md bg-rose-100 hover:bg-rose-200 text-rose-800 px-2 py-0.5 text-[11px] font-bold font-mono transition-colors border border-rose-200 cursor-pointer"
                          title={`Click to review question ${qNum}`}
                        >
                          Q{qNum}
                        </button>
                      ))}
                      <span className="text-[10px] text-slate-400 italic ml-1">
                        (Click question to review full solution)
                      </span>
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Time Analytics & Pacing Insights */}
        <div className="rounded-xl border border-slate-300 bg-white p-6 shadow-xs">
          <div className="flex items-center space-x-2 border-b border-slate-200 pb-3 mb-4">
            <Clock className="w-5 h-5 text-blue-600" />
            <h2 className="text-base font-bold text-slate-900">Time Management & Behavioral Analytics</h2>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mb-4">
            <div className="rounded-lg bg-slate-50 p-3.5 border border-slate-200">
              <div className="text-xs text-slate-500 font-semibold">Total Time ({activeMetrics.scopeLabel})</div>
              <div className="text-lg font-bold font-mono text-slate-800 mt-1">
                {formatSecs(activeMetrics.timeSpentSec)}
              </div>
              <div className="text-[10px] text-slate-400 mt-0.5">
                {activeScope === 'COLLECTIVE' ? 'Allocation: 270 mins total' : 'Allocation: 135 mins'}
              </div>
            </div>
            <div className="rounded-lg bg-slate-50 p-3.5 border border-slate-200">
              <div className="text-xs text-slate-500 font-semibold">Pacing Pace</div>
              <div className="text-lg font-bold font-mono text-slate-800 mt-1">
                {activeMetrics.avgTimePerQuestionSec}s / Question
              </div>
              <div className="text-[10px] text-slate-400 mt-0.5">Recommended: 90s / Question</div>
            </div>
            <div className="rounded-lg bg-slate-50 p-3.5 border border-slate-200">
              <div className="text-xs text-slate-500 font-semibold">Focus Retention</div>
              <div className="text-lg font-bold font-mono text-slate-800 mt-1">
                {attempt.focusLostCount} Tab Switches
              </div>
              <div className="text-[10px] text-slate-400 mt-0.5">Window focus changes recorded</div>
            </div>
          </div>

          {/* Time Insights list */}
          <div className="rounded-lg bg-blue-50/60 p-4 border border-blue-100 text-xs text-slate-800 space-y-1.5">
            <div className="font-bold uppercase text-blue-900 text-[11px] tracking-wider mb-1 flex items-center space-x-1.5">
              <Zap className="w-3.5 h-3.5 text-blue-600" />
              <span>Pacing Observations</span>
            </div>
            {result.timeInsights.map((insight, idx) => (
              <p key={idx}>• {insight}</p>
            ))}
          </div>
        </div>

        {/* Bottom Navigation Buttons */}
        <div className="flex flex-col sm:flex-row justify-between gap-3 pt-4 border-t border-slate-200 no-print">
          <button
            onClick={onReturnHome}
            className="flex items-center justify-center space-x-1.5 rounded-lg border border-slate-300 bg-white px-5 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-50"
          >
            <RotateCcw className="w-4 h-4" />
            <span>Return to Exam Home</span>
          </button>

          <div className="flex items-center space-x-3">
            <button
              onClick={onRetakeExam}
              className="flex items-center justify-center space-x-1.5 rounded-lg border border-slate-300 bg-white px-5 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-50"
            >
              <span>Retake Mock Exam</span>
            </button>
            <button
              onClick={handleReviewWithScope}
              className="flex items-center justify-center space-x-2 rounded-lg bg-blue-600 px-6 py-2.5 text-xs font-bold text-white shadow-md hover:bg-blue-700"
            >
              <span>
                {activeScope === 'SESSION_1'
                  ? 'Review Session 1 Questions (1–90)'
                  : activeScope === 'SESSION_2'
                  ? 'Review Session 2 Questions (91–180)'
                  : 'Review All 180 Questions (Collective)'}
              </span>
              <ArrowRight className="w-4 h-4" />
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
