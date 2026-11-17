import React, { useState, useEffect } from 'react';
import {
  ArrowLeft,
  Play,
  Zap,
  CheckCircle2,
  BarChart3,
  BookOpen,
  FileText,
  ExternalLink,
  Bookmark
} from 'lucide-react';
import {
  ALL_TOPICS,
  CFATopic,
  ExamAttempt,
  ExamConfig,
  OFFICIAL_2026_TOPIC_WEIGHTS
} from '../../types';
import { SecretSauceModal, TOPIC_REVISION_DATA } from '../modals/SecretSauceModal';
import { QuestionService } from '../../services/questionService';
import { StorageService, InFlightExamState } from '../../services/storageService';
import { ScoringService } from '../../services/scoringService';

interface TopicMasteryViewProps {
  onStartExam: (config: ExamConfig) => void;
  onResumeExam?: (examKey: string) => void;
  onViewAnalysis?: (attempt: ExamAttempt) => void;
  onBackToHome: () => void;
  onOpenPracticeQuiz?: (count?: number, topic?: CFATopic) => void;
}

interface TopicCardInfo {
  topic: CFATopic;
  session: 1 | 2;
  weight: string;
  questionCount: number;
  subtopics: string[];
  mock1Count: number;
  mock2Count: number;
  practiceCount: number;
  mock1TimeMin: number;
  mock2TimeMin: number;
}

export const TopicMasteryView: React.FC<TopicMasteryViewProps> = ({
  onStartExam,
  onResumeExam,
  onViewAnalysis,
  onBackToHome,
  onOpenPracticeQuiz
}) => {
  const [filterSession, setFilterSession] = useState<'all' | 1 | 2>('all');
  const [showSecretSauceModal, setShowSecretSauceModal] = useState(false);
  const [history, setHistory] = useState<ExamAttempt[]>([]);
  const [activeExams, setActiveExams] = useState<InFlightExamState[]>([]);
  const allQuestions = QuestionService.getAllQuestions();

  useEffect(() => {
    setHistory(StorageService.getExamHistory());
    setActiveExams(StorageService.getAllActiveExams());
  }, []);

  const topicDetails: Record<CFATopic, { subtopics: string[]; mockCount: number }> = {
    'Ethical and Professional Standards': {
      subtopics: ['Code of Ethics', 'Standards I-VII', 'GIPS Compliance', 'Soft Dollars & Best Execution'],
      mockCount: 25
    },
    'Quantitative Methods': {
      subtopics: ['Time Value of Money', 'Probability & Bayes', 'Distributions (Normal, t)', 'Hypothesis Testing', 'Simple Linear Regression'],
      mockCount: 25
    },
    'Economics': {
      subtopics: ['Demand & Supply Elasticity', 'Market Structures', 'Aggregate Output & GDP', 'Fiscal & Monetary Policy', 'Currency & Exchange Rates'],
      mockCount: 25
    },
    'Financial Statement Analysis': {
      subtopics: ['Revenue Recognition', 'EPS & Dilution', 'Inventories (FIFO/LIFO)', 'Long-lived Assets & Leases', 'Income Taxes & DuPont Analysis'],
      mockCount: 25
    },
    'Corporate Finance': {
      subtopics: ['Capital Budgeting (NPV/IRR)', 'WACC & Cost of Capital', 'Working Capital Management', 'Corporate Governance'],
      mockCount: 25
    },
    'Equities': {
      subtopics: ['Market Organization & Margin', 'Market Efficiency (EMH)', 'Industry Lifecycle & Porter 5', 'DDM & Multipliers (P/E, EV/EBITDA)'],
      mockCount: 25
    },
    'Fixed Income': {
      subtopics: ['Bond Pricing & Yields (YTM)', 'Spot & Forward Curves', 'Duration & Convexity', 'Credit Analysis & Spreads'],
      mockCount: 25
    },
    'Derivatives and Risk Management': {
      subtopics: ['Forwards & Futures Contracts', 'Interest Rate Swaps', 'Option Payoffs & Delta', 'Put-Call Parity & Strategies'],
      mockCount: 25
    },
    'Alternative Investments': {
      subtopics: ['Hedge Fund Strategies & Fees (2/20)', 'Private Equity (LBO/VC)', 'Real Estate NOI & Cap Rates', 'Commodities & Contango/Backwardation'],
      mockCount: 25
    },
    'Portfolio Construction': {
      subtopics: ['Portfolio Return & Covariance', 'Capital Allocation Line (CAL)', 'CAPM & Security Market Line', 'Sharpe / Treynor / Jensen Alpha', 'IPS & Risk Tolerance'],
      mockCount: 25
    }
  };

  const topicList: TopicCardInfo[] = ALL_TOPICS.map(topic => {
    const weightRange = OFFICIAL_2026_TOPIC_WEIGHTS[topic];
    // Exclude Mock 1 questions to preserve full isolation for user analysis
    const matchingQs = allQuestions.filter(q => q.topic === topic && !q.id.startsWith('MOCK1-'));
    const detail = topicDetails[topic] || { subtopics: [], mockCount: 25 };

    const p1 = matchingQs.filter(q => q.topicPartition === 'Topic Mock 1');
    const p2 = matchingQs.filter(q => q.topicPartition === 'Topic Mock 2');
    const p3 = matchingQs.filter(q => q.topicPartition === 'Topic Practice Session');

    const m1Count = p1.length > 0 ? p1.length : 25;
    const m2Count = p2.length > 0 ? p2.length : 25;
    const pCount = p3.length > 0 ? p3.length : 25;

    const m1TimeMins = Math.round((m1Count * 90) / 60);
    const m2TimeMins = Math.round((m2Count * 90) / 60);

    return {
      topic,
      session: weightRange.session,
      weight: `${Math.round(weightRange.min * 100)}–${Math.round(weightRange.max * 100)}%`,
      questionCount: matchingQs.length,
      subtopics: detail.subtopics,
      mock1Count: m1Count,
      mock2Count: m2Count,
      practiceCount: pCount,
      mock1TimeMin: m1TimeMins,
      mock2TimeMin: m2TimeMins
    };
  });

  const filteredTopics = topicList.filter(t => {
    if (filterSession === 'all') return true;
    return t.session === filterSession;
  });

  // Helper to evaluate in-flight active exam into an ExamAttempt on-the-fly
  const getActiveAttempt = (active: InFlightExamState): ExamAttempt => {
    const answeredCount = Object.keys(active.session1Answers || {}).length;
    const questionsToEval = active.session1Questions && active.session1Questions.length > 0
      ? (answeredCount > 0 && answeredCount < active.session1Questions.length && (active.currentQuestionIndex || 0) <= answeredCount
          ? active.session1Questions.slice(0, Math.max(answeredCount, active.currentQuestionIndex || 0))
          : active.session1Questions)
      : [];

    return {
      id: active.id,
      name: active.name || `${active.config.topicName} — Topic Mock ${active.config.topicMockNumber || 1}`,
      createdAt: active.session1StartedAt || Date.now(),
      completedAt: active.lastUpdated || Date.now(),
      session1TimeSpentSec: active.session1TimeSpentSec || 0,
      session2TimeSpentSec: 0,
      breakTimeSpentSec: 0,
      focusLostCount: 0,
      config: active.config,
      session1Questions: questionsToEval.length > 0 ? questionsToEval : (active.session1Questions || []),
      session2Questions: active.session2Questions || [],
      session1Answers: active.session1Answers || {},
      session2Answers: active.session2Answers || {},
      session1Marked: active.session1Marked || {},
      session2Marked: active.session2Marked || {},
      timing: active.timing || {},
      result: ScoringService.evaluateExam(
        questionsToEval.length > 0 ? questionsToEval : (active.session1Questions || []),
        active.session2Questions || [],
        active.session1Answers || {},
        active.session2Answers || {},
        active.timing || {},
        active.session1TimeSpentSec || 0,
        active.session2TimeSpentSec || 0
      )
    };
  };

  // Find active in-flight exam for a topic & mock partition
  const getTopicActiveExam = (topic: CFATopic, mockNum: 1 | 2 | 'practice') => {
    return activeExams.find(att => {
      if (att.config.topicName !== topic) return false;
      if (mockNum === 'practice') {
        return att.config.realism === 'practice';
      }
      return (att.config.topicMockNumber === mockNum || (!att.config.topicMockNumber && mockNum === 1)) &&
             att.config.realism !== 'practice';
    });
  };

  // Check historical accuracy for a specific topic and mock number
  const getTopicMockHistory = (topic: CFATopic, mockNum: 1 | 2) => {
    const matching = history.filter(
      att => (att.config.mode === 'topic_mock' || att.config.topicName === topic) &&
             att.config.topicName === topic &&
             (att.config.topicMockNumber === mockNum || (!att.config.topicMockNumber && mockNum === 1)) &&
             att.config.realism !== 'practice'
    );
    if (matching.length === 0) return null;
    const latest = matching[0];
    return {
      accuracy: latest.result?.overall.scorePercent ?? 0,
      correct: latest.result?.overall.correct ?? 0,
      total: latest.result?.overall.total ?? 0,
      attempt: latest
    };
  };

  const getTopicPracticeHistory = (topic: CFATopic) => {
    const matching = history.filter(
      att => (att.config.mode === 'topic_mock' || att.config.topicName === topic) &&
             att.config.topicName === topic &&
             att.config.realism === 'practice'
    );
    if (matching.length === 0) return null;
    const latest = matching[0];
    return {
      accuracy: latest.result?.overall.scorePercent ?? 0,
      correct: latest.result?.overall.correct ?? 0,
      total: latest.result?.overall.total ?? 0,
      attempt: latest
    };
  };

  const handleLaunchTopicMock = (
    topic: CFATopic,
    mockNum: 1 | 2 | 3,
    qCount: number,
    timeMins: number,
    realism: 'strict' | 'standard' | 'practice' = 'strict'
  ) => {
    const config: ExamConfig = {
      mode: 'topic_mock',
      topicName: topic,
      topicMockNumber: mockNum,
      realism: realism,
      questionCount: qCount,
      // For practice mode, setting to 0 gives an untimed session with a forward stopwatch that never auto-submits!
      session1TimeLimitSec: realism === 'practice' ? 0 : timeMins * 60,
      session2TimeLimitSec: 0,
      breakDurationSec: 0,
      randomizeQuestions: realism !== 'practice',
      randomizeChoices: false,
      instantFeedback: realism === 'practice'
    };

    onStartExam(config);
  };

  return (
    <div className="min-h-screen bg-slate-100 py-8 px-4 sm:px-6 lg:px-8 text-slate-900">
      <div className="mx-auto max-w-6xl space-y-6">
        {/* Header Bar */}
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 bg-white p-6 rounded-2xl border border-slate-300 shadow-sm">
          <div className="flex items-center space-x-3">
            <button
              onClick={onBackToHome}
              className="rounded-xl border border-slate-300 bg-white p-2.5 text-slate-600 hover:bg-slate-50 hover:text-slate-900 transition-colors"
              title="Return to Full Mocks Home"
            >
              <ArrowLeft className="w-5 h-5" />
            </button>
            <div>
              <div className="flex items-center space-x-2">
                <h1 className="text-xl font-extrabold text-slate-900 sm:text-2xl">
                  Topic Mastery Center
                </h1>
                <span className="rounded bg-blue-100 text-blue-800 text-[11px] font-bold px-2 py-0.5 border border-blue-200">
                  10 CFA Topics
                </span>
              </div>
              <p className="text-xs text-slate-500 mt-0.5">
                Master individual curriculum areas with dedicated timed mocks, question navigators, and deep subtopic diagnostics
              </p>
            </div>
          </div>

          {/* Action Buttons & Session Filter Tabs */}
          <div className="flex items-center flex-wrap gap-2.5">
            {onOpenPracticeQuiz && (
              <button
                onClick={() => onOpenPracticeQuiz()}
                className="flex items-center space-x-1.5 rounded-xl border border-amber-400 bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-400 hover:to-orange-400 px-3.5 py-2 text-xs font-black text-white transition-all shadow-2xs cursor-pointer"
                title="Practice & Learn Quiz with Instant Reveal from 2,810 Questions"
              >
                <Zap className="w-3.5 h-3.5 fill-white text-white" />
                <span>Rapid Learn Quiz</span>
              </button>
            )}
            <button
              onClick={() => setShowSecretSauceModal(true)}
              className="flex items-center space-x-1.5 rounded-xl border-2 border-indigo-600 bg-indigo-50/90 hover:bg-indigo-100 px-3.5 py-2 text-xs font-bold text-indigo-900 transition-colors shadow-2xs"
              title="Open Schweser Secret Sauce and High-Yield Master Formula Sheet"
            >
              <Bookmark className="w-3.5 h-3.5 text-indigo-600" />
              <span>Secret Sauce & Formulas</span>
            </button>

            <div className="flex items-center rounded-xl bg-slate-100 p-1 border border-slate-200 text-xs font-semibold">
              <button
                onClick={() => setFilterSession('all')}
                className={`px-3 py-1.5 rounded-lg transition-colors ${
                  filterSession === 'all'
                    ? 'bg-white text-slate-900 shadow-xs'
                    : 'text-slate-600 hover:text-slate-900'
                }`}
              >
                All 10 Topics
              </button>
              <button
                onClick={() => setFilterSession(1)}
                className={`px-3 py-1.5 rounded-lg transition-colors ${
                  filterSession === 1
                    ? 'bg-white text-slate-900 shadow-xs'
                    : 'text-slate-600 hover:text-slate-900'
                }`}
              >
                Session 1
              </button>
              <button
                onClick={() => setFilterSession(2)}
                className={`px-3 py-1.5 rounded-lg transition-colors ${
                  filterSession === 2
                    ? 'bg-white text-slate-900 shadow-xs'
                    : 'text-slate-600 hover:text-slate-900'
                }`}
              >
                Session 2
              </button>
            </div>
          </div>
        </div>

        {/* Active Topic Assessments Banner (Preserves In-Flight Mocks with Instant Analyze & Resume) */}
        {activeExams.filter(e => e.config.mode === 'topic_mock' || !!e.config.topicName).length > 0 && (
          <div className="rounded-2xl border border-amber-300 bg-amber-50/80 p-5 shadow-xs space-y-3">
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-2">
                <span className="relative flex h-3 w-3">
                  <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-amber-400 opacity-75"></span>
                  <span className="relative inline-flex rounded-full h-3 w-3 bg-amber-500"></span>
                </span>
                <h2 className="text-sm font-bold text-amber-950 uppercase tracking-wide">
                  Active Topic Assessment In Progress
                </h2>
              </div>
              <span className="text-xs font-semibold text-amber-800 hidden sm:inline">
                Answers, Timers & Progress Preserved
              </span>
            </div>

            <div className="space-y-2.5">
              {activeExams
                .filter(e => e.config.mode === 'topic_mock' || !!e.config.topicName)
                .map(active => {
                  const answeredCount = Object.keys(active.session1Answers || {}).length;
                  const totalQs = active.session1Questions?.length || active.config.questionCount || 25;
                  const evalAttempt = getActiveAttempt(active);
                  const currentAccuracy = evalAttempt.result?.overall?.scorePercent ?? 0;

                  return (
                    <div
                      key={active.id}
                      className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 bg-white p-4 rounded-xl border border-amber-200 shadow-2xs"
                    >
                      <div>
                        <div className="flex items-center space-x-2">
                          <h3 className="font-bold text-slate-900 text-sm">
                            {active.name || `${active.config.topicName} — Topic Mock ${active.config.topicMockNumber || 1}`}
                          </h3>
                          <span className="rounded bg-amber-100 text-amber-800 text-[10px] font-bold px-2 py-0.5 border border-amber-300">
                            Paused at Q{(active.currentQuestionIndex || 0) + 1}
                          </span>
                        </div>
                        <p className="text-xs text-slate-500 mt-1">
                          <strong className="text-slate-700 font-mono">{answeredCount}</strong> of {totalQs} answered •
                          Current Score: <strong className="text-emerald-700 font-mono">{currentAccuracy}%</strong> •
                          Time Spent: {Math.floor((active.session1TimeSpentSec || 0) / 60)}m {(active.session1TimeSpentSec || 0) % 60}s
                        </p>
                      </div>

                      <div className="flex items-center gap-2">
                        {onViewAnalysis && (
                          <button
                            onClick={() => onViewAnalysis(evalAttempt)}
                            className="flex items-center space-x-1.5 rounded-lg border border-blue-300 bg-blue-50 px-3 py-2 text-xs font-bold text-blue-700 hover:bg-blue-100 transition-colors shadow-2xs"
                            title="Analyze questions answered so far with justifications and full explanations"
                          >
                            <BarChart3 className="w-3.5 h-3.5 text-blue-600" />
                            <span>Analyze Mock</span>
                          </button>
                        )}

                        {onResumeExam && (
                          <button
                            onClick={() => onResumeExam(active.examKey || active.id)}
                            className="flex items-center space-x-1.5 rounded-lg bg-blue-600 hover:bg-blue-700 px-4 py-2 text-xs font-bold text-white transition-colors shadow-2xs"
                          >
                            <Play className="w-3.5 h-3.5 fill-white" />
                            <span>Resume Test</span>
                          </button>
                        )}
                      </div>
                    </div>
                  );
                })}
            </div>
          </div>
        )}

        {/* 10 Topic Cards Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
          {filteredTopics.map((item) => {
            const m1Hist = getTopicMockHistory(item.topic, 1);
            const m2Hist = getTopicMockHistory(item.topic, 2);
            const pracHist = getTopicPracticeHistory(item.topic);

            return (
              <div
                key={item.topic}
                className="rounded-2xl border border-slate-300 bg-white p-6 shadow-xs flex flex-col justify-between hover:border-slate-400 transition-all"
              >
                <div>
                  {/* Topic Card Top Metadata */}
                  <div className="flex items-start justify-between gap-2 mb-2">
                    <div>
                      <span className="inline-block rounded bg-blue-50 text-blue-700 text-[10px] font-bold px-2 py-0.5 border border-blue-200 mb-1">
                        Paper Session {item.session} • Weight: {item.weight}
                      </span>
                      <h2 className="text-base font-bold text-slate-900 leading-snug">
                        {item.topic}
                      </h2>
                    </div>
                    <span className="text-[11px] font-mono text-slate-500 font-semibold bg-slate-50 px-2 py-1 rounded border border-slate-200 shrink-0">
                      {item.questionCount} Qs Available
                    </span>
                  </div>

                  {/* Subtopic Tags */}
                  <div className="my-3 flex flex-wrap gap-1.5">
                    {item.subtopics.map((sub, sIdx) => (
                      <span
                        key={sIdx}
                        className="rounded bg-slate-100 px-2 py-0.5 text-[10px] font-medium text-slate-600"
                      >
                        {sub}
                      </span>
                    ))}
                  </div>

                  {/* Secret Sauce & Formula Sheet Topic Quick Jump Bar */}
                  {(() => {
                    const rev = TOPIC_REVISION_DATA.find(r => r.topic === item.topic);
                    if (!rev) return null;
                    return (
                      <div className="mt-2 pt-2 border-t border-slate-100 flex flex-wrap items-center justify-between gap-1.5 text-xs">
                        <a
                          href={`/CFA_Level_1_Super_Master_Revision_Compendium.pdf#page=${rev.masterSheetPage}`}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center space-x-1 text-indigo-800 hover:text-indigo-950 bg-indigo-50 hover:bg-indigo-100 px-2 py-1 rounded-md border border-indigo-200 text-[11px] font-bold transition-colors"
                          title={`Open Super Master Revision Compendium for ${item.topic} (Page ${rev.masterSheetPage})`}
                        >
                          <BarChart3 className="w-3 h-3 text-indigo-600" />
                          <span>Compendium (p. {rev.masterSheetPage})</span>
                          <ExternalLink className="w-2.5 h-2.5 text-indigo-400" />
                        </a>

                        <a
                          href={`/Secret_Sauce_2025.pdf#page=${rev.secretSaucePage}`}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center space-x-1 text-blue-700 hover:text-blue-900 bg-blue-50/80 hover:bg-blue-100/90 px-2 py-1 rounded-md border border-blue-200 text-[11px] font-semibold transition-colors"
                          title={`Open Schweser Secret Sauce for ${item.topic} (${rev.secretSauceRange})`}
                        >
                          <BookOpen className="w-3 h-3 text-blue-600" />
                          <span>Secret Sauce {rev.secretSauceRange}</span>
                          <ExternalLink className="w-2.5 h-2.5 text-blue-400" />
                        </a>

                        <a
                          href={`/CFA_Level_1_Secret_Sauce_Formula_Sheet.pdf#page=${rev.formulaSheetPage}`}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center space-x-1 text-slate-700 hover:text-slate-900 bg-slate-100 hover:bg-slate-200 px-2 py-1 rounded-md border border-slate-200 text-[11px] font-semibold transition-colors"
                          title={`Open Quick Formula Sheet for ${item.topic} (Page ${rev.formulaSheetPage})`}
                        >
                          <FileText className="w-3 h-3 text-slate-600" />
                          <span>Formulas (p. {rev.formulaSheetPage})</span>
                          <ExternalLink className="w-2.5 h-2.5 text-slate-400" />
                        </a>
                      </div>
                    );
                  })()}
                </div>

                {/* Action Buttons for Mocks 1 & 2 */}
                <div className="mt-4 pt-4 border-t border-slate-200 space-y-2.5">
                  <div className="grid grid-cols-2 gap-2">
                    {/* Topic Mock 1 */}
                    {(() => {
                      const m1Active = getTopicActiveExam(item.topic, 1);
                      const m1Answered = m1Active ? Object.keys(m1Active.session1Answers || {}).length : 0;
                      const hasAttemptOrActive = !!m1Hist || (!!m1Active && m1Answered > 0);

                      return (
                        <div className={`rounded-xl border p-3 flex flex-col justify-between ${
                          m1Hist ? 'border-emerald-300 bg-emerald-50/40' : m1Active ? 'border-amber-300 bg-amber-50/40' : 'border-slate-200 bg-slate-50'
                        }`}>
                          <div>
                            <div className="flex items-center justify-between">
                              <span className="text-xs font-bold text-slate-800">
                                Topic Mock 1
                              </span>
                              {m1Hist ? (
                                <span className="flex items-center space-x-0.5 text-[10px] font-bold text-emerald-800 bg-emerald-100 px-1.5 py-0.5 rounded border border-emerald-300">
                                  <CheckCircle2 className="w-2.5 h-2.5 text-emerald-600" />
                                  <span>{m1Hist.accuracy}%</span>
                                </span>
                              ) : m1Active ? (
                                <span className="text-[10px] font-bold text-amber-800 bg-amber-100 px-1.5 py-0.5 rounded border border-amber-300">
                                  Paused ({m1Answered}/{m1Active.session1Questions?.length || item.mock1Count})
                                </span>
                              ) : null}
                            </div>
                            <div className="text-[11px] text-slate-500 font-mono mt-0.5">
                              {item.mock1Count} Qs • {item.mock1TimeMin} Min
                            </div>
                          </div>

                          <div className="mt-3 flex flex-col gap-1.5">
                            {/* Analyze Mock 1 Button */}
                            {hasAttemptOrActive && onViewAnalysis && (
                              <button
                                onClick={() => {
                                  if (m1Hist) {
                                    onViewAnalysis(m1Hist.attempt);
                                  } else if (m1Active) {
                                    onViewAnalysis(getActiveAttempt(m1Active));
                                  }
                                }}
                                className="flex items-center justify-center space-x-1 w-full rounded-lg border border-blue-300 bg-blue-50/90 hover:bg-blue-100 px-2.5 py-1.5 text-xs font-bold text-blue-800 transition-colors shadow-2xs"
                                title="Analyze mock diagnostics, score, justifications, and answers"
                              >
                                <BarChart3 className="w-3 h-3 text-blue-700" />
                                <span>Analyze Mock 1</span>
                              </button>
                            )}

                            {/* Resume or Start / Retake */}
                            {m1Active && onResumeExam ? (
                              <button
                                onClick={() => onResumeExam(m1Active.examKey || m1Active.id)}
                                className="flex items-center justify-center space-x-1 w-full rounded-lg bg-blue-600 hover:bg-blue-700 px-2.5 py-1.5 text-xs font-bold text-white transition-colors shadow-2xs"
                              >
                                <Play className="w-3 h-3 fill-white" />
                                <span>Resume Mock 1</span>
                              </button>
                            ) : (
                              <button
                                onClick={() =>
                                  handleLaunchTopicMock(item.topic, 1, item.mock1Count, item.mock1TimeMin, 'strict')
                                }
                                className={`flex items-center justify-center space-x-1 w-full rounded-lg px-2.5 py-1.5 text-xs font-bold transition-colors shadow-2xs ${
                                  m1Hist
                                    ? 'border border-slate-300 bg-white text-slate-700 hover:bg-slate-100'
                                    : 'bg-blue-600 hover:bg-blue-700 text-white'
                                }`}
                              >
                                <Play className="w-3 h-3 fill-current" />
                                <span>{m1Hist ? 'Retake Mock 1' : 'Start Mock 1'}</span>
                              </button>
                            )}
                          </div>
                        </div>
                      );
                    })()}

                    {/* Topic Mock 2 */}
                    {(() => {
                      const m2Active = getTopicActiveExam(item.topic, 2);
                      const m2Answered = m2Active ? Object.keys(m2Active.session1Answers || {}).length : 0;
                      const hasAttemptOrActive = !!m2Hist || (!!m2Active && m2Answered > 0);

                      return (
                        <div className={`rounded-xl border p-3 flex flex-col justify-between ${
                          m2Hist ? 'border-emerald-300 bg-emerald-50/40' : m2Active ? 'border-amber-300 bg-amber-50/40' : 'border-slate-200 bg-slate-50'
                        }`}>
                          <div>
                            <div className="flex items-center justify-between">
                              <span className="text-xs font-bold text-slate-800">
                                Topic Mock 2
                              </span>
                              {m2Hist ? (
                                <span className="flex items-center space-x-0.5 text-[10px] font-bold text-emerald-800 bg-emerald-100 px-1.5 py-0.5 rounded border border-emerald-300">
                                  <CheckCircle2 className="w-2.5 h-2.5 text-emerald-600" />
                                  <span>{m2Hist.accuracy}%</span>
                                </span>
                              ) : m2Active ? (
                                <span className="text-[10px] font-bold text-amber-800 bg-amber-100 px-1.5 py-0.5 rounded border border-amber-300">
                                  Paused ({m2Answered}/{m2Active.session1Questions?.length || item.mock2Count})
                                </span>
                              ) : null}
                            </div>
                            <div className="text-[11px] text-slate-500 font-mono mt-0.5">
                              {item.mock2Count} Qs • {item.mock2TimeMin} Min
                            </div>
                          </div>

                          <div className="mt-3 flex flex-col gap-1.5">
                            {/* Analyze Mock 2 Button */}
                            {hasAttemptOrActive && onViewAnalysis && (
                              <button
                                onClick={() => {
                                  if (m2Hist) {
                                    onViewAnalysis(m2Hist.attempt);
                                  } else if (m2Active) {
                                    onViewAnalysis(getActiveAttempt(m2Active));
                                  }
                                }}
                                className="flex items-center justify-center space-x-1 w-full rounded-lg border border-blue-300 bg-blue-50/90 hover:bg-blue-100 px-2.5 py-1.5 text-xs font-bold text-blue-800 transition-colors shadow-2xs"
                                title="Analyze mock diagnostics, score, justifications, and answers"
                              >
                                <BarChart3 className="w-3 h-3 text-blue-700" />
                                <span>Analyze Mock 2</span>
                              </button>
                            )}

                            {/* Resume or Start / Retake */}
                            {m2Active && onResumeExam ? (
                              <button
                                onClick={() => onResumeExam(m2Active.examKey || m2Active.id)}
                                className="flex items-center justify-center space-x-1 w-full rounded-lg bg-blue-600 hover:bg-blue-700 px-2.5 py-1.5 text-xs font-bold text-white transition-colors shadow-2xs"
                              >
                                <Play className="w-3 h-3 fill-white" />
                                <span>Resume Mock 2</span>
                              </button>
                            ) : (
                              <button
                                onClick={() =>
                                  handleLaunchTopicMock(item.topic, 2, item.mock2Count, item.mock2TimeMin, 'strict')
                                }
                                className={`flex items-center justify-center space-x-1 w-full rounded-lg px-2.5 py-1.5 text-xs font-bold transition-colors shadow-2xs ${
                                  m2Hist
                                    ? 'border border-slate-300 bg-white text-slate-700 hover:bg-slate-100'
                                    : 'bg-blue-600 hover:bg-blue-700 text-white'
                                }`}
                              >
                                <Play className="w-3 h-3 fill-current" />
                                <span>{m2Hist ? 'Retake Mock 2' : 'Start Mock 2'}</span>
                              </button>
                            )}
                          </div>
                        </div>
                      );
                    })()}
                  </div>

                  {/* Instant Feedback Practice Section with Analyze & Practice */}
                  {(() => {
                    const pracActive = getTopicActiveExam(item.topic, 'practice');
                    const hasPracAttemptOrActive = !!pracHist || (!!pracActive && Object.keys(pracActive.session1Answers || {}).length > 0);

                    return (
                      <div className="flex flex-col sm:flex-row gap-1.5">
                        <button
                          onClick={() =>
                            pracActive && onResumeExam
                              ? onResumeExam(pracActive.examKey || pracActive.id)
                              : handleLaunchTopicMock(item.topic, 3, item.practiceCount, 0, 'practice')
                          }
                          className="flex-1 flex items-center justify-center space-x-1.5 rounded-lg border border-amber-300 bg-amber-50/80 hover:bg-amber-100/90 py-2 px-3 text-xs font-bold text-amber-950 shadow-2xs transition-colors"
                        >
                          <Zap className="w-3.5 h-3.5 text-amber-600 fill-amber-500" />
                          <span>
                            {pracActive
                              ? `Resume Practice (${Object.keys(pracActive.session1Answers || {}).length}/${item.practiceCount} Qs)`
                              : `Practice Session (${item.practiceCount} Qs • Untimed)`}
                            {pracHist && !pracActive && ` — Last: ${pracHist.accuracy}%`}
                          </span>
                        </button>

                        {hasPracAttemptOrActive && onViewAnalysis && (
                          <button
                            onClick={() => {
                              if (pracHist) {
                                onViewAnalysis(pracHist.attempt);
                              } else if (pracActive) {
                                onViewAnalysis(getActiveAttempt(pracActive));
                              }
                            }}
                            className="flex items-center justify-center space-x-1 rounded-lg border border-amber-300 bg-amber-100/80 hover:bg-amber-200/90 px-3 py-2 text-xs font-bold text-amber-900 shadow-2xs transition-colors shrink-0"
                            title="Analyze practice session justifications and explanations"
                          >
                            <BarChart3 className="w-3.5 h-3.5 text-amber-800" />
                            <span>Analyze Practice</span>
                          </button>
                        )}
                      </div>
                    );
                  })()}
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Secret Sauce & Formula Sheet Modal */}
      <SecretSauceModal
        isOpen={showSecretSauceModal}
        onClose={() => setShowSecretSauceModal(false)}
      />
    </div>
  );
};
