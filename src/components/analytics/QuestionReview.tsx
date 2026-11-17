import React, { useState, useMemo, useEffect, useRef, useCallback } from 'react';
import {
  ArrowLeft,
  CheckCircle2,
  XCircle,
  AlertCircle,
  Star,
  Clock,
  BookOpen,
  Search,
  Maximize,
  Minimize,
  Calculator,
  ChevronLeft,
  ChevronRight,
  ChevronUp,
  ChevronDown,
  Menu,
  X,
  Sliders,
  LayoutList,
  Zap,
  PanelRight,
  PanelRightClose,
  PanelRightOpen,
  Layers,
  RotateCcw,
  Eye,
  EyeOff,
  Bookmark,
  ExternalLink
} from 'lucide-react';
import { ALL_TOPICS, CFATopic, ChoiceKey, ExamAttempt, Question, QuestionTiming } from '../../types';
import { FormattedText, MathRenderer } from '../common/MathRenderer';
import { OptionExplanationReview } from '../common/OptionExplanationReview';
import { DataTable } from '../common/DataTable';
import { FinancialChart } from '../common/FinancialChart';
import { FinancialCalculator } from '../calculator/FinancialCalculator';
import { LOSAnalysisService } from '../../services/losAnalysisService';

export interface QuestionReviewProps {
  attempt?: ExamAttempt;
  sessionQuestions?: Question[];
  sessionAnswers?: Record<string, ChoiceKey>;
  sessionMarked?: Record<string, boolean>;
  timing?: Record<string, QuestionTiming>;
  title?: string;
  onBackToResults: () => void;
  initialQuestionIndex?: number;
  initialSessionFilter?: SessionFilter;
}

type FilterStatus = 'ALL' | 'CORRECT' | 'INCORRECT' | 'UNANSWERED' | 'MARKED' | 'SLOW';
type SessionFilter = 'ALL' | 1 | 2;

export const QuestionReview: React.FC<QuestionReviewProps> = ({
  attempt,
  sessionQuestions,
  sessionAnswers,
  sessionMarked,
  timing: propTiming,
  title: propTitle,
  onBackToResults,
  initialQuestionIndex = 0,
  initialSessionFilter = 'ALL'
}) => {
  // Core datasets resolution
  const allQuestions = useMemo(() => {
    if (attempt) {
      return [...attempt.session1Questions, ...attempt.session2Questions];
    }
    return sessionQuestions || [];
  }, [attempt, sessionQuestions]);

  const allAnswers: Record<string, ChoiceKey> = useMemo(() => {
    if (attempt) {
      return { ...attempt.session1Answers, ...attempt.session2Answers };
    }
    return sessionAnswers || {};
  }, [attempt, sessionAnswers]);

  const allMarked: Record<string, boolean> = useMemo(() => {
    if (attempt) {
      return { ...attempt.session1Marked, ...attempt.session2Marked };
    }
    return sessionMarked || {};
  }, [attempt, sessionMarked]);

  const allTiming: Record<string, QuestionTiming> = useMemo(() => {
    if (attempt) {
      return attempt.timing || {};
    }
    return propTiming || {};
  }, [attempt, propTiming]);

  const displayTitle = useMemo(() => {
    if (attempt?.name) return attempt.name;
    if (propTitle) return propTitle;
    return 'CFA Level I — Mock Exam Analysis';
  }, [attempt, propTitle]);

  const hasMultipleSessions = useMemo(() => {
    if (attempt) {
      return attempt.session1Questions.length > 0 && attempt.session2Questions.length > 0;
    }
    return false;
  }, [attempt]);

  // View mode: 'cbt' (Fullscreen CBT Simulator layout) or 'list' (Vertical continuous scroll)
  const [viewMode, setViewMode] = useState<'cbt' | 'list'>('cbt');

  // Tab & Panel Visibility States (with persistence)
  const [isTopBarVisible, setIsTopBarVisible] = useState<boolean>(() => {
    try {
      const saved = localStorage.getItem('cfa_review_show_top_bar');
      return saved !== null ? saved === 'true' : true;
    } catch {
      return true;
    }
  });

  const [isBottomBarVisible, setIsBottomBarVisible] = useState<boolean>(() => {
    try {
      const saved = localStorage.getItem('cfa_review_show_bottom_bar');
      return saved !== null ? saved === 'true' : true;
    } catch {
      return true;
    }
  });

  const [isNavigatorVisible, setIsNavigatorVisible] = useState<boolean>(() => {
    try {
      const saved = localStorage.getItem('cfa_review_show_navigator');
      return saved !== null ? saved === 'true' : true;
    } catch {
      return true;
    }
  });

  const [isTabMenuOpen, setIsTabMenuOpen] = useState<boolean>(false);

  // Sync tab visibility preferences to localStorage
  useEffect(() => {
    try {
      localStorage.setItem('cfa_review_show_top_bar', String(isTopBarVisible));
    } catch {
      // Ignore storage errors
    }
  }, [isTopBarVisible]);

  useEffect(() => {
    try {
      localStorage.setItem('cfa_review_show_bottom_bar', String(isBottomBarVisible));
    } catch {
      // Ignore storage errors
    }
  }, [isBottomBarVisible]);

  useEffect(() => {
    try {
      localStorage.setItem('cfa_review_show_navigator', String(isNavigatorVisible));
    } catch {
      // Ignore storage errors
    }
  }, [isNavigatorVisible]);

  // Focus Mode helper (all 3 tabs minimized)
  const isFocusMode = !isTopBarVisible && !isBottomBarVisible && !isNavigatorVisible;

  const toggleFocusMode = useCallback(() => {
    if (!isTopBarVisible && !isBottomBarVisible && !isNavigatorVisible) {
      // Currently in focus mode -> restore all 3 tabs
      setIsTopBarVisible(true);
      setIsBottomBarVisible(true);
      setIsNavigatorVisible(true);
    } else {
      // Currently some tabs are open -> minimize all 3 tabs
      setIsTopBarVisible(false);
      setIsBottomBarVisible(false);
      setIsNavigatorVisible(false);
    }
    setIsTabMenuOpen(false);
  }, [isTopBarVisible, isBottomBarVisible, isNavigatorVisible]);

  // Filter States
  const [statusFilter, setStatusFilter] = useState<FilterStatus>('ALL');
  const [topicFilter, setTopicFilter] = useState<CFATopic | 'ALL'>('ALL');
  const [sessionFilter, setSessionFilter] = useState<SessionFilter>(initialSessionFilter || 'ALL');
  const [searchQuery, setSearchQuery] = useState<string>('');

  // Active question index in CBT mode
  const [currentFilteredIndex, setCurrentFilteredIndex] = useState<number>(initialQuestionIndex);

  // Modals and Drawers
  const [isCalculatorOpen, setIsCalculatorOpen] = useState<boolean>(false);
  const [isNavigatorOpen, setIsNavigatorOpen] = useState<boolean>(false);
  const [isFullscreen, setIsFullscreen] = useState<boolean>(false);

  // Scroll ref for smooth top reset on navigation
  const questionScrollRef = useRef<HTMLDivElement>(null);

  // Sync fullscreen status
  useEffect(() => {
    const handleFsChange = () => {
      setIsFullscreen(!!document.fullscreenElement);
    };
    document.addEventListener('fullscreenchange', handleFsChange);
    return () => document.removeEventListener('fullscreenchange', handleFsChange);
  }, []);

  const toggleFullscreen = () => {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen().catch(err => {
        console.warn('Fullscreen request blocked', err);
      });
    } else {
      if (document.exitFullscreen) {
        document.exitFullscreen().catch(err => {
          console.warn('Exit fullscreen blocked', err);
        });
      }
    }
  };

  // Metrics calculation
  const metrics = useMemo(() => {
    let correct = 0;
    let incorrect = 0;
    let unanswered = 0;
    let marked = 0;
    let slow = 0;

    allQuestions.forEach(q => {
      const ans = allAnswers[q.id];
      const isAttempted = ans !== undefined;
      const isCorrect = isAttempted && ans === q.correctAnswer;
      const isMarked = !!allMarked[q.id];
      const timeMs = allTiming[q.id]?.totalTimeSpentMs || 0;

      if (!isAttempted) unanswered++;
      else if (isCorrect) correct++;
      else incorrect++;

      if (isMarked) marked++;
      if (timeMs > 100000) slow++;
    });

    const total = allQuestions.length;
    const scorePercent = total > 0 ? Math.round((correct / total) * 100) : 0;

    return { total, correct, incorrect, unanswered, marked, slow, scorePercent };
  }, [allQuestions, allAnswers, allMarked, allTiming]);

  // Question session membership lookup
  const getQuestionSession = useCallback((qId: string): 1 | 2 => {
    if (attempt && attempt.session2Questions.some(q => q.id === qId)) {
      return 2;
    }
    return 1;
  }, [attempt]);

  // Filter questions based on all criteria
  const filteredQuestions = useMemo(() => {
    return allQuestions.filter(q => {
      const userAns = allAnswers[q.id];
      const isAttempted = userAns !== undefined;
      const isCorrect = isAttempted && userAns === q.correctAnswer;
      const isMarked = !!allMarked[q.id];
      const timeMs = allTiming[q.id]?.totalTimeSpentMs || 0;
      const isSlow = timeMs > 100000;

      // Status filter
      if (statusFilter === 'CORRECT' && !isCorrect) return false;
      if (statusFilter === 'INCORRECT' && (!isAttempted || isCorrect)) return false;
      if (statusFilter === 'UNANSWERED' && isAttempted) return false;
      if (statusFilter === 'MARKED' && !isMarked) return false;
      if (statusFilter === 'SLOW' && !isSlow) return false;

      // Topic filter
      if (topicFilter !== 'ALL' && q.topic !== topicFilter) return false;

      // Session filter
      if (hasMultipleSessions && sessionFilter !== 'ALL') {
        const qSession = getQuestionSession(q.id);
        if (qSession !== sessionFilter) return false;
      }

      // Search query
      if (searchQuery.trim().length > 0) {
        const query = searchQuery.toLowerCase().trim();
        const matchesText = q.questionText.toLowerCase().includes(query);
        const matchesExplanation = q.explanation.toLowerCase().includes(query);
        const matchesSubtopic = q.subtopic?.toLowerCase().includes(query) || false;
        if (!matchesText && !matchesExplanation && !matchesSubtopic) return false;
      }

      return true;
    });
  }, [
    allQuestions,
    allAnswers,
    allMarked,
    allTiming,
    statusFilter,
    topicFilter,
    sessionFilter,
    hasMultipleSessions,
    getQuestionSession,
    searchQuery
  ]);

  // Ensure currentFilteredIndex is always valid
  useEffect(() => {
    if (currentFilteredIndex >= filteredQuestions.length) {
      setCurrentFilteredIndex(Math.max(0, filteredQuestions.length - 1));
    }
  }, [filteredQuestions.length, currentFilteredIndex]);

  // Active question in CBT view
  const currentQuestion = filteredQuestions[currentFilteredIndex] || filteredQuestions[0];
  const currentGlobalIndex = currentQuestion
    ? allQuestions.findIndex(q => q.id === currentQuestion.id)
    : 0;

  // Auto-scroll to top of question panel when changing question
  useEffect(() => {
    if (questionScrollRef.current) {
      questionScrollRef.current.scrollTo({ top: 0, behavior: 'instant' });
    }
  }, [currentQuestion?.id]);

  // Navigation handlers
  const handlePrev = useCallback(() => {
    setCurrentFilteredIndex(prev => Math.max(0, prev - 1));
  }, []);

  const handleNext = useCallback(() => {
    setCurrentFilteredIndex(prev => Math.min(filteredQuestions.length - 1, prev + 1));
  }, [filteredQuestions.length]);

  const jumpToQuestionByGlobalIndex = useCallback((globalIdx: number) => {
    const targetQ = allQuestions[globalIdx];
    if (!targetQ) return;

    // Check if target question is in currently filtered list
    const filteredIdx = filteredQuestions.findIndex(q => q.id === targetQ.id);
    if (filteredIdx !== -1) {
      setCurrentFilteredIndex(filteredIdx);
    } else {
      // If it is filtered out by status/topic/session, reset filters to ALL so user sees the clicked question
      setStatusFilter('ALL');
      setTopicFilter('ALL');
      setSessionFilter('ALL');
      setSearchQuery('');
      setCurrentFilteredIndex(globalIdx);
    }
  }, [allQuestions, filteredQuestions]);

  // Jump to the next incorrect question from current position
  const jumpToNextIncorrect = useCallback(() => {
    if (metrics.incorrect === 0) return;
    const startIdx = currentGlobalIndex + 1;
    for (let i = 0; i < allQuestions.length; i++) {
      const idx = (startIdx + i) % allQuestions.length;
      const q = allQuestions[idx];
      const ans = allAnswers[q.id];
      if (ans !== undefined && ans !== q.correctAnswer) {
        jumpToQuestionByGlobalIndex(idx);
        return;
      }
    }
  }, [metrics.incorrect, currentGlobalIndex, allQuestions, allAnswers, jumpToQuestionByGlobalIndex]);

  // Keyboard navigation & controls in Review mode
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      // Don't intercept if typing in an input or textarea
      if (['INPUT', 'TEXTAREA', 'SELECT'].includes((e.target as HTMLElement).tagName)) {
        return;
      }

      // Do NOT intercept if modifier keys like Cmd or Ctrl are pressed (e.g. Cmd+C to copy text)
      if (e.metaKey || e.ctrlKey || e.altKey) {
        return;
      }

      if (e.key === 'ArrowLeft') {
        e.preventDefault();
        handlePrev();
      } else if (e.key === 'ArrowRight') {
        e.preventDefault();
        handleNext();
      } else if (e.key === 'z' || e.key === 'Z') {
        e.preventDefault();
        toggleFocusMode();
      } else if (e.key === 't' || e.key === 'T') {
        e.preventDefault();
        setIsTopBarVisible(prev => !prev);
      } else if (e.key === 'b' || e.key === 'B') {
        e.preventDefault();
        setIsBottomBarVisible(prev => !prev);
      } else if (e.key === 'n' || e.key === 'N') {
        e.preventDefault();
        setIsNavigatorVisible(prev => !prev);
      } else if (e.key === 'Escape') {
        if (isCalculatorOpen) {
          setIsCalculatorOpen(false);
        } else if (isTabMenuOpen) {
          setIsTabMenuOpen(false);
        } else if (isNavigatorOpen) {
          setIsNavigatorOpen(false);
        }
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [viewMode, handlePrev, handleNext, toggleFocusMode, isCalculatorOpen, isTabMenuOpen, isNavigatorOpen]);

  // Helper to render question stem with table and chart support
  const renderQuestionStem = (question: Question) => {
    return (
      <div className="mb-6">
        {question.tableData && question.questionText.includes('[TABLE]') ? (
          (() => {
            const parts = question.questionText.split('[TABLE]');
            const beforeTable = parts[0]?.trim();
            const afterTable = parts.slice(1).join('[TABLE]').trim();

            return (
              <div className="space-y-4">
                {beforeTable && (
                  <div className="text-base font-normal text-slate-900 leading-relaxed sm:text-lg">
                    <FormattedText text={beforeTable} />
                  </div>
                )}
                <div className="my-4">
                  <DataTable tableData={question.tableData} />
                </div>
                {afterTable && (
                  <div className="text-base font-normal text-slate-900 leading-relaxed sm:text-lg">
                    <FormattedText text={afterTable} />
                  </div>
                )}
              </div>
            );
          })()
        ) : (
          <>
            <div className="text-base font-normal text-slate-900 leading-relaxed sm:text-lg">
              <FormattedText text={question.questionText} />
            </div>

            {question.tableData && (
              <div className="my-4">
                <DataTable tableData={question.tableData} />
              </div>
            )}
          </>
        )}

        {question.chartData && (
          <div className="my-4">
            <FinancialChart chartData={question.chartData} />
          </div>
        )}
      </div>
    );
  };

  // Helper to render choices with clear correct answer and user choice highlights
  const renderChoices = (question: Question) => {
    const userAns = allAnswers[question.id];
    const isAttempted = userAns !== undefined;

    const choices: { key: ChoiceKey; text: string }[] = [
      { key: 'A', text: question.choices.A },
      { key: 'B', text: question.choices.B },
      { key: 'C', text: question.choices.C }
    ];

    return (
      <div className="space-y-3 my-6" role="radiogroup" aria-label="Review Choices">
        {choices.map(choice => {
          const isUserSelection = userAns === choice.key;
          const isCorrectChoice = question.correctAnswer === choice.key;

          return (
            <div
              key={choice.key}
              className={`flex items-start space-x-3.5 rounded-xl border p-4 transition-all ${
                isCorrectChoice
                  ? 'border-emerald-500 bg-emerald-50/80 text-emerald-950 ring-1 ring-emerald-500 shadow-2xs font-medium'
                  : isUserSelection
                  ? 'border-rose-500 bg-rose-50/80 text-rose-950 ring-1 ring-rose-500 shadow-2xs font-medium'
                  : 'border-slate-200 bg-slate-50/50 text-slate-700'
              }`}
            >
              {/* Radio badge indicator */}
              <div className="flex pt-0.5 items-center shrink-0">
                <div
                  className={`flex h-6 w-6 items-center justify-center rounded-full text-xs font-bold font-mono transition-colors ${
                    isCorrectChoice
                      ? 'bg-emerald-600 text-white shadow-xs'
                      : isUserSelection
                      ? 'bg-rose-600 text-white shadow-xs'
                      : 'border border-slate-400 bg-white text-slate-600'
                  }`}
                >
                  {choice.key}
                </div>
              </div>

              {/* Choice Content */}
              <div className="flex-1 text-sm sm:text-base leading-relaxed">
                <FormattedText text={choice.text} />
              </div>

              {/* Status Badges */}
              <div className="shrink-0 text-xs font-bold font-mono">
                {isCorrectChoice && (
                  <span className="inline-flex items-center space-x-1.5 rounded-md bg-emerald-100 px-2.5 py-1 text-emerald-800 border border-emerald-300 shadow-2xs">
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700" />
                    <span>Correct Choice {isUserSelection ? '(Your Choice)' : ''}</span>
                  </span>
                )}
                {isUserSelection && !isCorrectChoice && (
                  <span className="inline-flex items-center space-x-1.5 rounded-md bg-rose-100 px-2.5 py-1 text-rose-800 border border-rose-300 shadow-2xs">
                    <XCircle className="w-3.5 h-3.5 text-rose-700" />
                    <span>Your Choice (Incorrect)</span>
                  </span>
                )}
              </div>
            </div>
          );
        })}

        {/* Unanswered banner if user skipped */}
        {!isAttempted && (
          <div className="flex items-center space-x-2 rounded-lg bg-amber-50 px-3.5 py-2 text-xs font-semibold text-amber-800 border border-amber-200">
            <AlertCircle className="w-4 h-4 text-amber-600 shrink-0" />
            <span>You did not answer this question during the exam. Correct answer is Option {question.correctAnswer}.</span>
          </div>
        )}
      </div>
    );
  };

  // Helper to render pedagogical solution box
  const renderSolutionBox = (question: Question) => {
    const userAns = allAnswers[question.id];
    const timeSpentSec = Math.round((allTiming[question.id]?.totalTimeSpentMs || 0) / 1000);

    return (
      <div className="mt-6 rounded-xl border border-blue-200/90 bg-blue-50/40 p-5 sm:p-6 shadow-2xs space-y-4">
        {/* Solution Header */}
        <div className="flex flex-wrap items-center justify-between gap-2 border-b border-blue-200/70 pb-3">
          <div className="flex items-center space-x-2">
            <BookOpen className="w-5 h-5 text-blue-600" />
            <h3 className="text-sm font-bold uppercase tracking-wider text-blue-950">
              Detailed Solution & Pedagogical Rationale
            </h3>
          </div>
          <span className="rounded-md bg-blue-100/90 px-3 py-1 text-xs font-bold font-mono text-blue-900 border border-blue-300">
            Correct Answer: Option {question.correctAnswer}
          </span>
        </div>

        {/* Mathematical Formula Box if available */}
        {question.formula && (
          <div className="rounded-lg border border-blue-200 bg-white p-4 shadow-2xs">
            <div className="text-[11px] font-bold uppercase tracking-wider text-slate-500 mb-1.5 flex items-center space-x-1.5">
              <Zap className="w-3.5 h-3.5 text-blue-600" />
              <span>Governing CFA Formula / Equation:</span>
            </div>
            <div className="overflow-x-auto py-1 text-center">
              <MathRenderer content={question.formula} block={true} />
            </div>
          </div>
        )}

        {/* Main Step-by-Step Pedagogical Explanation */}
        <div className="text-sm sm:text-base text-slate-800 leading-relaxed">
          <OptionExplanationReview question={question} userAnswer={userAns} />
        </div>

        {/* Pacing & Diagnostic Footer */}
        <div className="flex flex-wrap items-center justify-between gap-2 border-t border-blue-200/60 pt-3 text-xs text-slate-600">
          <div className="flex items-center space-x-2">
            <span className="font-semibold text-slate-700">Topic:</span>
            <span className="rounded bg-white px-2 py-0.5 border border-slate-200 font-medium text-slate-800">
              {question.topic}
            </span>
            {question.subtopic && (
              <span className="text-slate-500">• {question.subtopic}</span>
            )}
          </div>

          <div className="flex items-center space-x-3 font-mono text-[11px]">
            <span className="flex items-center space-x-1">
              <Clock className="w-3.5 h-3.5 text-slate-500" />
              <span>Time Spent: <strong className="text-slate-900">{timeSpentSec}s</strong></span>
            </span>
            <span className="text-slate-300">|</span>
            <span className="text-slate-500">Benchmark: 90s</span>
          </div>
        </div>
      </div>
    );
  };

  // ==========================================
  // VIEW MODE: CBT SIMULATOR VIEW (Default)
  // ==========================================
  if (viewMode === 'cbt') {
    const isFirst = currentFilteredIndex === 0;
    const isLast = currentFilteredIndex === filteredQuestions.length - 1;
    const userAns = currentQuestion ? allAnswers[currentQuestion.id] : undefined;
    const isAttempted = userAns !== undefined;
    const isCorrect = isAttempted && userAns === currentQuestion?.correctAnswer;
    const isMarked = currentQuestion ? !!allMarked[currentQuestion.id] : false;

    return (
      <div className="flex h-screen flex-col bg-slate-50 font-sans overflow-hidden relative">
        {/* ========================================================== */}
        {/* TOP TAB: CBT HEADER (Can be minimized) */}
        {/* ========================================================== */}
        {isTopBarVisible ? (
          <header className="sticky top-0 z-40 flex h-14 w-full shrink-0 items-center justify-between border-b border-slate-800 bg-slate-900 px-4 text-slate-100 shadow-md">
            {/* Left: Branding & Navigator Drawer Button */}
            <div className="flex items-center space-x-3">
              <button
                onClick={() => {
                  setIsNavigatorVisible(true);
                  setIsNavigatorOpen(!isNavigatorOpen);
                }}
                className="rounded p-1.5 text-slate-300 hover:bg-slate-800 hover:text-white lg:hidden"
                title="Toggle Question Navigator"
              >
                <Menu className="w-5 h-5" />
              </button>
              <div className="flex items-center space-x-2">
                <span className="text-sm font-bold tracking-wide uppercase text-slate-100 line-clamp-1 max-w-[180px] sm:max-w-xs md:max-w-md">
                  {displayTitle}
                </span>
                <span className="hidden sm:inline-flex items-center rounded bg-blue-950 px-2 py-0.5 text-[11px] font-bold text-blue-300 border border-blue-800">
                  Analysis Mode
                </span>
              </div>
            </div>

            {/* Center: Question Progress & Session Badge */}
            <div className="flex items-center space-x-2 text-xs">
              {hasMultipleSessions && (
                <span className="rounded bg-slate-800 px-2.5 py-1 font-bold text-slate-300 border border-slate-700 hidden sm:inline">
                  Session {currentQuestion ? getQuestionSession(currentQuestion.id) : 1}
                </span>
              )}
              <span className="text-slate-300 font-medium">
                Question <strong className="text-white font-mono">{currentGlobalIndex + 1}</strong> of{' '}
                <strong className="text-white font-mono">{allQuestions.length}</strong>
              </span>
              {filteredQuestions.length !== allQuestions.length && (
                <span className="rounded bg-blue-900/60 px-2 py-0.5 text-[11px] font-bold text-blue-200 border border-blue-700">
                  Filter: {currentFilteredIndex + 1}/{filteredQuestions.length}
                </span>
              )}
            </div>

            {/* Right: Tab Minimize Controls, View Switcher, Calculator, Fullscreen, Back */}
            <div className="flex items-center space-x-1.5 sm:space-x-2">
              {/* Tab Visibility Dropdown Menu Button */}
              <div className="relative">
                <button
                  onClick={() => setIsTabMenuOpen(!isTabMenuOpen)}
                  className={`flex items-center space-x-1 rounded px-2.5 py-1.5 text-xs font-semibold border transition-all ${
                    isTabMenuOpen || isFocusMode
                      ? 'bg-blue-600 text-white border-blue-500 shadow-xs'
                      : 'bg-slate-800 hover:bg-slate-700 text-slate-200 border-slate-700'
                  }`}
                  title="Minimize or Toggle Tabs (Top, Bottom, Right)"
                >
                  <Layers className="w-3.5 h-3.5 text-blue-300" />
                  <span className="hidden md:inline">Tabs</span>
                  <ChevronDown className="w-3 h-3 ml-0.5 opacity-70" />
                </button>

                {/* Tabs Visibility Popover */}
                {isTabMenuOpen && (
                  <>
                    <div
                      className="fixed inset-0 z-50 bg-transparent"
                      onClick={() => setIsTabMenuOpen(false)}
                    />
                    <div className="absolute right-0 mt-2 w-64 rounded-xl border border-slate-700 bg-slate-900 p-3 text-slate-100 shadow-2xl z-50 space-y-2">
                      <div className="flex items-center justify-between border-b border-slate-800 pb-2 text-xs font-bold uppercase tracking-wider text-slate-400">
                        <span>Tab & Panel Controls</span>
                        <button
                          onClick={() => setIsTabMenuOpen(false)}
                          className="rounded p-0.5 hover:bg-slate-800 text-slate-400 hover:text-white"
                        >
                          <X className="w-3.5 h-3.5" />
                        </button>
                      </div>

                      {/* Focus Mode (Minimize All 3 Tabs) */}
                      <button
                        onClick={toggleFocusMode}
                        className={`w-full flex items-center justify-between rounded-lg px-2.5 py-2 text-xs font-bold transition-colors ${
                          isFocusMode
                            ? 'bg-blue-600 text-white'
                            : 'bg-slate-800 hover:bg-slate-700 text-blue-300'
                        }`}
                      >
                        <div className="flex items-center space-x-2">
                          {isFocusMode ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                          <span>{isFocusMode ? 'Exit Focus Mode' : 'Focus Mode (Hide All 3)'}</span>
                        </div>
                        <span className="font-mono text-[10px] text-slate-400">[Z]</span>
                      </button>

                      <div className="space-y-1 pt-1 border-t border-slate-800 text-xs">
                        {/* Top Tab Toggle */}
                        <div
                          onClick={() => setIsTopBarVisible(!isTopBarVisible)}
                          className="flex items-center justify-between rounded-md p-2 hover:bg-slate-800 cursor-pointer transition-colors"
                        >
                          <div className="flex items-center space-x-2">
                            <ChevronUp className="w-4 h-4 text-slate-400" />
                            <span>Top Header Tab</span>
                          </div>
                          <div className="flex items-center space-x-1.5">
                            <span className="text-[10px] font-mono text-slate-500">[T]</span>
                            <span className={`h-2.5 w-2.5 rounded-full ${isTopBarVisible ? 'bg-emerald-500' : 'bg-slate-600'}`} />
                          </div>
                        </div>

                        {/* Right Tab Toggle (Navigator) */}
                        <div
                          onClick={() => setIsNavigatorVisible(!isNavigatorVisible)}
                          className="flex items-center justify-between rounded-md p-2 hover:bg-slate-800 cursor-pointer transition-colors"
                        >
                          <div className="flex items-center space-x-2">
                            <PanelRight className="w-4 h-4 text-slate-400" />
                            <span>Right Navigator Tab</span>
                          </div>
                          <div className="flex items-center space-x-1.5">
                            <span className="text-[10px] font-mono text-slate-500">[N]</span>
                            <span className={`h-2.5 w-2.5 rounded-full ${isNavigatorVisible ? 'bg-emerald-500' : 'bg-slate-600'}`} />
                          </div>
                        </div>

                        {/* Bottom Tab Toggle (Toolbar) */}
                        <div
                          onClick={() => setIsBottomBarVisible(!isBottomBarVisible)}
                          className="flex items-center justify-between rounded-md p-2 hover:bg-slate-800 cursor-pointer transition-colors"
                        >
                          <div className="flex items-center space-x-2">
                            <ChevronDown className="w-4 h-4 text-slate-400" />
                            <span>Bottom Toolbar Tab</span>
                          </div>
                          <div className="flex items-center space-x-1.5">
                            <span className="text-[10px] font-mono text-slate-500">[B]</span>
                            <span className={`h-2.5 w-2.5 rounded-full ${isBottomBarVisible ? 'bg-emerald-500' : 'bg-slate-600'}`} />
                          </div>
                        </div>
                      </div>

                      <div className="border-t border-slate-800 pt-2 text-[10px] text-slate-400 leading-tight">
                        Tip: You can always use <kbd className="rounded bg-slate-800 px-1 py-0.5 border border-slate-700">←</kbd> and <kbd className="rounded bg-slate-800 px-1 py-0.5 border border-slate-700">→</kbd> to navigate even with tabs minimized.
                      </div>
                    </div>
                  </>
                )}
              </div>

              {/* View Mode Switcher Toggle */}
              <div className="flex items-center bg-slate-800 p-0.5 rounded-lg border border-slate-700 text-xs">
                <button
                  onClick={() => setViewMode('cbt')}
                  className="flex items-center space-x-1 px-2 py-1 rounded bg-blue-600 text-white font-bold shadow-xs"
                  title="CBT Simulator Single Question View"
                >
                  <Sliders className="w-3.5 h-3.5" />
                  <span className="hidden md:inline">CBT</span>
                </button>
                <button
                  onClick={() => setViewMode('list')}
                  className="flex items-center space-x-1 px-2 py-1 rounded text-slate-300 hover:text-white transition-colors"
                  title="List View of all questions"
                >
                  <LayoutList className="w-3.5 h-3.5" />
                  <span className="hidden md:inline">List</span>
                </button>
              </div>

              {/* Financial Calculator Trigger Button */}
              <button
                onClick={() => setIsCalculatorOpen(true)}
                className="flex items-center space-x-1 rounded bg-blue-700 hover:bg-blue-600 px-2 py-1.5 text-xs font-semibold text-white shadow-xs transition-colors"
                title="Open Financial Calculator"
              >
                <Calculator className="w-4 h-4" />
                <span className="hidden lg:inline">Calc</span>
              </button>

              {/* Fullscreen Button */}
              <button
                onClick={toggleFullscreen}
                className="rounded p-1.5 text-slate-300 hover:bg-slate-800 hover:text-white transition-colors hidden sm:block"
                title={isFullscreen ? 'Exit Fullscreen' : 'Enter Fullscreen'}
              >
                {isFullscreen ? <Minimize className="w-4 h-4" /> : <Maximize className="w-4 h-4" />}
              </button>

              {/* Direct Minimize Top Bar Button */}
              <button
                onClick={() => setIsTopBarVisible(false)}
                className="rounded p-1.5 text-slate-400 hover:bg-slate-800 hover:text-slate-200 transition-colors"
                title="Minimize Top Header (Shortcut: T)"
              >
                <ChevronUp className="w-4 h-4" />
              </button>

              {/* Return to Results / Exit */}
              <button
                onClick={onBackToResults}
                className="flex items-center space-x-1 rounded bg-slate-800 hover:bg-slate-700 border border-slate-700 px-2.5 py-1.5 text-xs font-semibold text-slate-200 transition-colors"
                title="Return to Results Dashboard"
              >
                <ArrowLeft className="w-4 h-4" />
                <span className="hidden sm:inline">Results</span>
              </button>
            </div>
          </header>
        ) : (
          /* Floating Pill when Top Tab is minimized */
          <div className="fixed top-2.5 left-1/2 -translate-x-1/2 z-40 flex items-center space-x-2.5 rounded-full bg-slate-900/95 text-slate-200 px-3.5 py-1.5 shadow-2xl border border-slate-700 backdrop-blur-md text-xs transition-all animate-in fade-in duration-200">
            <span className="font-mono font-bold text-white">
              Q {currentGlobalIndex + 1} / {allQuestions.length}
            </span>
            <span className="text-slate-600">•</span>
            {isCorrect ? (
              <span className="text-emerald-400 font-semibold flex items-center space-x-1">
                <CheckCircle2 className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Correct</span>
              </span>
            ) : isAttempted ? (
              <span className="text-rose-400 font-semibold flex items-center space-x-1">
                <XCircle className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Incorrect</span>
              </span>
            ) : (
              <span className="text-amber-400 font-semibold">Unanswered</span>
            )}

            <div className="h-3 w-px bg-slate-700" />

            {/* Quick Calculator */}
            <button
              onClick={() => setIsCalculatorOpen(true)}
              className="p-1 rounded text-slate-400 hover:text-white transition-colors"
              title="Open Calculator"
            >
              <Calculator className="w-3.5 h-3.5" />
            </button>

            {/* Restore Top Tab Button */}
            <button
              onClick={() => setIsTopBarVisible(true)}
              className="flex items-center space-x-1 rounded bg-slate-800 hover:bg-slate-700 px-2.5 py-1 text-[11px] font-semibold text-blue-300 hover:text-white transition-colors border border-slate-700"
              title="Restore Top Tab (Header) (Shortcut: T)"
            >
              <ChevronDown className="w-3.5 h-3.5" />
              <span>Show Top</span>
            </button>

            {/* Restore All Tabs Button (if in focus mode) */}
            {isFocusMode && (
              <button
                onClick={toggleFocusMode}
                className="flex items-center space-x-1 rounded bg-blue-600 hover:bg-blue-500 px-2.5 py-1 text-[11px] font-bold text-white transition-colors shadow-2xs"
                title="Restore All Tabs (Header, Navigator, Toolbar) (Shortcut: Z)"
              >
                <RotateCcw className="w-3 h-3" />
                <span>Restore All</span>
              </button>
            )}

            <div className="h-3 w-px bg-slate-700" />

            {/* Return to Results */}
            <button
              onClick={onBackToResults}
              className="p-1 rounded text-slate-400 hover:text-white transition-colors"
              title="Return to Results"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
            </button>
          </div>
        )}

        {/* ========================================================== */}
        {/* MAIN BODY: QUESTION PANEL + RIGHT NAVIGATOR TAB */}
        {/* ========================================================== */}
        <div className="flex flex-1 overflow-hidden relative">
          {/* Active Question Scrollable View */}
          <main
            ref={questionScrollRef}
            className={`flex-1 overflow-y-auto px-4 py-6 md:px-8 ${
              isBottomBarVisible ? 'pb-24' : 'pb-16'
            } ${!isTopBarVisible ? 'pt-14' : ''}`}
          >
            {currentQuestion ? (
              <div className={`mx-auto ${isNavigatorVisible ? 'max-w-4xl' : 'max-w-5xl'} transition-all duration-200`}>
                {/* Top Metadata Header */}
                <div className="mb-4 flex flex-wrap items-center justify-between gap-2 border-b border-slate-200 pb-3">
                  <div className="flex items-center space-x-2">
                    <span className="text-base font-bold text-slate-900 font-mono">
                      Question {currentGlobalIndex + 1}
                    </span>
                    <span className="text-xs text-slate-400 font-medium font-mono">
                      of {allQuestions.length}
                    </span>
                    <span className="rounded bg-slate-100 px-2.5 py-0.5 text-xs font-semibold text-slate-700 border border-slate-200">
                      {currentQuestion.topic}
                    </span>
                  </div>

                  <div className="flex items-center space-x-2">
                    {/* Status Badge */}
                    {isCorrect ? (
                      <span className="inline-flex items-center space-x-1 rounded-md bg-emerald-100 px-2.5 py-1 text-xs font-bold text-emerald-800 border border-emerald-300">
                        <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700" />
                        <span>Correct</span>
                      </span>
                    ) : isAttempted ? (
                      <span className="inline-flex items-center space-x-1 rounded-md bg-rose-100 px-2.5 py-1 text-xs font-bold text-rose-800 border border-rose-300">
                        <XCircle className="w-3.5 h-3.5 text-rose-700" />
                        <span>Incorrect</span>
                      </span>
                    ) : (
                      <span className="inline-flex items-center space-x-1 rounded-md bg-amber-100 px-2.5 py-1 text-xs font-bold text-amber-800 border border-amber-300">
                        <AlertCircle className="w-3.5 h-3.5 text-amber-700" />
                        <span>Unanswered</span>
                      </span>
                    )}

                    {/* Flagged/Marked Badge */}
                    {isMarked && (
                      <span className="inline-flex items-center space-x-1 rounded-md bg-amber-50 px-2 py-1 text-xs font-semibold text-amber-800 border border-amber-300">
                        <Star className="w-3.5 h-3.5 fill-amber-500 text-amber-500" />
                        <span>Marked</span>
                      </span>
                    )}

                    {/* Subtopic */}
                    {currentQuestion.subtopic && (
                      <span className="hidden text-xs text-slate-500 font-medium sm:inline">
                        • {currentQuestion.subtopic}
                      </span>
                    )}

                    {/* Secret Sauce LOS Badge */}
                    {(() => {
                      const los = LOSAnalysisService.getQuestionLOS(currentQuestion);
                      if (!los) return null;
                      return (
                        <a
                          href={`/Secret_Sauce_2025.pdf#page=${los.page}`}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center space-x-1 rounded bg-indigo-50 hover:bg-indigo-100 text-indigo-900 border border-indigo-200 px-2 py-0.5 text-[11px] font-bold transition-colors cursor-pointer"
                          title={`Schweser Secret Sauce (2025) Lesson: ${los.title} (Page ${los.page})`}
                        >
                          <Bookmark className="w-3 h-3 text-indigo-600" />
                          <span>LOS {los.id}: {los.title} (p. {los.page})</span>
                          <ExternalLink className="w-2.5 h-2.5 text-indigo-400" />
                        </a>
                      );
                    })()}

                    {/* Difficulty Badge */}
                    <span
                      className={`rounded px-2 py-0.5 text-[11px] font-semibold ${
                        currentQuestion.difficulty === 'Easy'
                          ? 'bg-emerald-50 text-emerald-700 border border-emerald-200'
                          : currentQuestion.difficulty === 'Hard'
                          ? 'bg-purple-50 text-purple-700 border border-purple-200'
                          : 'bg-blue-50 text-blue-700 border border-blue-200'
                      }`}
                    >
                      {currentQuestion.difficulty}
                    </span>
                  </div>
                </div>

                {/* Question Stem Body */}
                {renderQuestionStem(currentQuestion)}

                {/* Choices (A, B, C) */}
                {renderChoices(currentQuestion)}

                {/* Pedagogical Explanation Box */}
                {renderSolutionBox(currentQuestion)}
              </div>
            ) : (
              <div className="mx-auto max-w-xl text-center py-20">
                <BookOpen className="mx-auto w-12 h-12 text-slate-300 mb-3" />
                <h3 className="text-base font-bold text-slate-800">No Questions Match Current Filter</h3>
                <p className="text-xs text-slate-500 mt-1 mb-4">
                  Adjust your filter tabs or topic selection to view questions.
                </p>
                <button
                  onClick={() => {
                    setStatusFilter('ALL');
                    setTopicFilter('ALL');
                    setSessionFilter('ALL');
                    setSearchQuery('');
                  }}
                  className="rounded-lg bg-blue-600 px-4 py-2 text-xs font-bold text-white shadow-sm hover:bg-blue-700"
                >
                  Reset All Filters
                </button>
              </div>
            )}
          </main>

          {/* ========================================================== */}
          {/* RIGHT TAB: QUESTION NAVIGATOR (Can be minimized) */}
          {/* ========================================================== */}
          {isNavigatorVisible ? (
            <aside
              className={`fixed ${isTopBarVisible ? 'inset-y-14' : 'inset-y-0'} right-0 z-30 w-80 transform border-l border-slate-300 bg-white p-4 shadow-xl transition-transform duration-200 ease-in-out lg:static lg:block lg:w-80 lg:transform-none lg:shadow-none flex flex-col ${
                isNavigatorOpen ? 'translate-x-0' : 'translate-x-full lg:translate-x-0'
              }`}
            >
              <div className="flex h-full flex-col">
                {/* Navigator Header with Minimize Button */}
                <div className="flex items-center justify-between border-b border-slate-200 pb-3">
                  <div>
                    <h2 className="text-xs font-bold uppercase tracking-wider text-slate-900">
                      Question Navigator
                    </h2>
                    <div className="text-[11px] text-slate-500 font-mono">
                      Score: <strong className="text-blue-600">{metrics.correct}</strong> of {metrics.total} ({metrics.scorePercent}%)
                    </div>
                  </div>

                  <div className="flex items-center space-x-1">
                    {/* Minimize Right Tab Button */}
                    <button
                      onClick={() => {
                        setIsNavigatorVisible(false);
                        setIsNavigatorOpen(false);
                      }}
                      className="rounded p-1 text-slate-400 hover:bg-slate-100 hover:text-slate-700 transition-colors"
                      title="Minimize Right Tab (Navigator) (Shortcut: N)"
                    >
                      <PanelRightClose className="w-4 h-4" />
                    </button>

                    {/* Mobile Close Drawer Button */}
                    <button
                      onClick={() => setIsNavigatorOpen(false)}
                      className="rounded p-1 text-slate-400 hover:bg-slate-100 hover:text-slate-700 lg:hidden"
                      title="Close Drawer"
                    >
                      <X className="w-4 h-4" />
                    </button>
                  </div>
                </div>

                {/* Status Filter Tabs in Navigator */}
                <div className="flex flex-wrap gap-1 py-2.5 border-b border-slate-100 text-[11px]">
                  {[
                    { id: 'ALL' as FilterStatus, label: 'All', count: metrics.total },
                    { id: 'INCORRECT' as FilterStatus, label: 'Incorrect', count: metrics.incorrect, color: 'text-rose-700' },
                    { id: 'CORRECT' as FilterStatus, label: 'Correct', count: metrics.correct, color: 'text-emerald-700' },
                    { id: 'UNANSWERED' as FilterStatus, label: 'Blank', count: metrics.unanswered, color: 'text-amber-700' },
                    { id: 'MARKED' as FilterStatus, label: 'Marked', count: metrics.marked, color: 'text-amber-600' }
                  ].map(tab => (
                    <button
                      key={tab.id}
                      onClick={() => {
                        setStatusFilter(tab.id);
                        setCurrentFilteredIndex(0);
                      }}
                      className={`rounded px-2 py-1 font-semibold transition-colors ${
                        statusFilter === tab.id
                          ? 'bg-blue-600 text-white shadow-2xs'
                          : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                      }`}
                    >
                      <span>{tab.label}</span>
                      <span className="ml-1 opacity-75 font-mono text-[10px]">({tab.count})</span>
                    </button>
                  ))}
                </div>

                {/* Session Selector (If Full Mock) */}
                {hasMultipleSessions && (
                  <div className="flex items-center space-x-1 py-2 border-b border-slate-100 text-[11px]">
                    <span className="text-slate-500 font-medium">Session:</span>
                    {(['ALL', 1, 2] as const).map(s => (
                      <button
                        key={s}
                        onClick={() => {
                          setSessionFilter(s);
                          setCurrentFilteredIndex(0);
                        }}
                        className={`rounded px-2 py-0.5 font-semibold transition-colors ${
                          sessionFilter === s
                            ? 'bg-slate-800 text-white'
                            : 'text-slate-600 hover:bg-slate-100'
                        }`}
                      >
                        {s === 'ALL' ? 'Both' : `S${s}`}
                      </button>
                    ))}
                  </div>
                )}

                {/* Topic Selector Filter */}
                <div className="py-2 border-b border-slate-100">
                  <select
                    value={topicFilter}
                    onChange={e => {
                      setTopicFilter(e.target.value as CFATopic | 'ALL');
                      setCurrentFilteredIndex(0);
                    }}
                    className="w-full rounded border border-slate-300 bg-slate-50 px-2 py-1 text-[11px] text-slate-800 focus:border-blue-500 focus:outline-hidden"
                  >
                    <option value="ALL">All CFA Topics</option>
                    {ALL_TOPICS.map(topic => (
                      <option key={topic} value={topic}>
                        {topic}
                      </option>
                    ))}
                  </select>
                </div>

                {/* Quick Jump Action Button */}
                {metrics.incorrect > 0 && (
                  <div className="pt-2 pb-1">
                    <button
                      onClick={jumpToNextIncorrect}
                      className="w-full flex items-center justify-center space-x-1.5 rounded bg-rose-50 border border-rose-200 px-2 py-1.5 text-xs font-bold text-rose-800 hover:bg-rose-100 transition-colors shadow-2xs"
                    >
                      <XCircle className="w-3.5 h-3.5 text-rose-600" />
                      <span>Jump to Next Mistake</span>
                    </button>
                  </div>
                )}

                {/* Question Grid */}
                <div className="flex-1 overflow-y-auto pr-1 py-2">
                  <div className="grid grid-cols-5 gap-1.5">
                    {allQuestions.map((q, globalIdx) => {
                      const ans = allAnswers[q.id];
                      const isAtt = ans !== undefined;
                      const isCorr = isAtt && ans === q.correctAnswer;
                      const isMrk = !!allMarked[q.id];
                      const isCurrent = currentQuestion && q.id === currentQuestion.id;

                      // Check if question matches current filter
                      const matchesFilter = filteredQuestions.some(fq => fq.id === q.id);

                      return (
                        <button
                          key={q.id}
                          onClick={() => {
                            jumpToQuestionByGlobalIndex(globalIdx);
                            if (window.innerWidth < 1024) setIsNavigatorOpen(false);
                          }}
                          className={`relative flex h-9 w-full items-center justify-center rounded text-xs font-bold font-mono transition-all ${
                            isCurrent
                              ? 'ring-2 ring-blue-600 ring-offset-2 z-10 scale-105 shadow-sm'
                              : ''
                          } ${
                            !matchesFilter
                              ? 'opacity-30'
                              : ''
                          } ${
                            isCorr
                              ? 'bg-emerald-600 text-white hover:bg-emerald-700'
                              : isAtt
                              ? 'bg-rose-600 text-white hover:bg-rose-700'
                              : 'bg-amber-100 text-amber-950 border border-amber-400 hover:bg-amber-200'
                          }`}
                          title={`Question ${globalIdx + 1}: ${
                            isCorr ? 'Correct' : isAtt ? 'Incorrect' : 'Unanswered'
                          }${isMrk ? ' (Marked)' : ''}`}
                        >
                          <span>{globalIdx + 1}</span>

                          {/* Star flag on corner */}
                          {isMrk && (
                            <Star
                              className="absolute top-0.5 right-0.5 w-2.5 h-2.5 fill-amber-300 text-amber-300 drop-shadow-xs"
                            />
                          )}
                        </button>
                      );
                    })}
                  </div>
                </div>

                {/* Navigator Legend */}
                <div className="border-t border-slate-200 pt-2 text-[10px] text-slate-600 space-y-1">
                  <div className="font-bold text-slate-500 uppercase tracking-wider text-[9px]">
                    Color Legend
                  </div>
                  <div className="grid grid-cols-2 gap-1 text-[10px]">
                    <div className="flex items-center space-x-1.5">
                      <span className="h-2.5 w-2.5 rounded bg-emerald-600 shrink-0" />
                      <span>Correct</span>
                    </div>
                    <div className="flex items-center space-x-1.5">
                      <span className="h-2.5 w-2.5 rounded bg-rose-600 shrink-0" />
                      <span>Incorrect</span>
                    </div>
                    <div className="flex items-center space-x-1.5">
                      <span className="h-2.5 w-2.5 rounded bg-amber-100 border border-amber-400 shrink-0" />
                      <span>Unanswered</span>
                    </div>
                    <div className="flex items-center space-x-1.5">
                      <span className="h-2.5 w-2.5 rounded ring-2 ring-blue-600 ring-offset-1 bg-white shrink-0" />
                      <span>Current</span>
                    </div>
                  </div>
                </div>
              </div>
            </aside>
          ) : (
            /* Floating Right Tab Handle when Navigator is minimized */
            <button
              onClick={() => setIsNavigatorVisible(true)}
              className="fixed right-0 top-1/2 -translate-y-1/2 z-30 flex items-center space-x-1 rounded-l-xl bg-slate-900/90 hover:bg-blue-600 text-slate-300 hover:text-white px-2 py-4 border-l border-t border-b border-slate-700 shadow-xl backdrop-blur-md transition-all cursor-pointer group"
              title="Show Right Tab (Navigator) (Shortcut: N)"
            >
              <PanelRightOpen className="w-4 h-4 text-blue-400 group-hover:text-white" />
              <span className="text-[11px] font-bold [writing-mode:vertical-rl] tracking-wider uppercase hidden sm:inline">
                Navigator
              </span>
            </button>
          )}
        </div>

        {/* ========================================================== */}
        {/* BOTTOM TAB: CBT NAVIGATION TOOLBAR (Can be minimized) */}
        {/* ========================================================== */}
        {isBottomBarVisible ? (
          <footer className="sticky bottom-0 z-40 flex h-16 w-full shrink-0 items-center justify-between border-t border-slate-800 bg-slate-900 px-4 text-slate-100 shadow-lg">
            {/* Left: Active Question Status Summary & Mistake Jump */}
            <div className="flex items-center space-x-2 sm:space-x-3">
              {isCorrect ? (
                <span className="inline-flex items-center space-x-1 rounded bg-emerald-950 px-2.5 py-1 text-xs font-bold text-emerald-300 border border-emerald-800">
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  <span>Correct</span>
                </span>
              ) : isAttempted ? (
                <span className="inline-flex items-center space-x-1 rounded bg-rose-950 px-2.5 py-1 text-xs font-bold text-rose-300 border border-rose-800">
                  <XCircle className="w-3.5 h-3.5" />
                  <span>Incorrect</span>
                </span>
              ) : (
                <span className="inline-flex items-center space-x-1 rounded bg-amber-950 px-2.5 py-1 text-xs font-bold text-amber-300 border border-amber-800">
                  <AlertCircle className="w-3.5 h-3.5" />
                  <span>Unanswered</span>
                </span>
              )}

              {isMarked && (
                <span className="inline-flex items-center space-x-1 rounded bg-amber-400 text-slate-950 px-2 py-1 text-xs font-bold">
                  <Star className="w-3 h-3 fill-slate-950" />
                  <span className="hidden sm:inline">Marked</span>
                </span>
              )}

              {metrics.incorrect > 0 && (
                <button
                  onClick={jumpToNextIncorrect}
                  className="hidden md:flex items-center space-x-1 rounded bg-slate-800 hover:bg-slate-700 px-2.5 py-1 text-xs text-rose-300 border border-slate-700 transition-colors"
                  title="Jump directly to your next incorrect question"
                >
                  <span>Next Mistake</span>
                  <ChevronRight className="w-3.5 h-3.5" />
                </button>
              )}
            </div>

            {/* Center: Question Progress + Keyboard Arrow Hint */}
            <div className="flex items-center space-x-2 text-xs">
              <span className="text-slate-300">
                <strong className="text-white font-mono">{currentGlobalIndex + 1}</strong> of{' '}
                <strong className="text-white font-mono">{allQuestions.length}</strong>
              </span>
              <span className="hidden md:inline text-slate-500">•</span>
              <span className="hidden md:inline text-[11px] text-slate-400">
                Navigate with <kbd className="rounded bg-slate-800 px-1.5 py-0.5 font-mono text-slate-200 border border-slate-700">←</kbd> and <kbd className="rounded bg-slate-800 px-1.5 py-0.5 font-mono text-slate-200 border border-slate-700">→</kbd> keys
              </span>
            </div>

            {/* Right: PREVIOUS, NEXT, Minimize Bottom Bar, and Exit Buttons */}
            <div className="flex items-center space-x-2 sm:space-x-3">
              <button
                onClick={handlePrev}
                disabled={isFirst}
                className="flex items-center space-x-1 rounded bg-slate-800 px-3.5 py-2 text-xs font-semibold text-slate-200 hover:bg-slate-700 disabled:opacity-40 disabled:hover:bg-slate-800 border border-slate-700 transition-colors"
                title="Previous Question (Shortcut: Left Arrow)"
              >
                <ChevronLeft className="w-4 h-4" />
                <span className="hidden sm:inline">PREVIOUS</span>
              </button>

              <button
                onClick={handleNext}
                disabled={isLast}
                className="flex items-center space-x-1 rounded bg-blue-600 px-4 py-2 text-xs font-bold text-white hover:bg-blue-500 disabled:opacity-40 disabled:hover:bg-blue-600 border border-blue-500 transition-colors shadow-sm"
                title="Next Question (Shortcut: Right Arrow)"
              >
                <span>NEXT</span>
                <ChevronRight className="w-4 h-4" />
              </button>

              {/* Direct Minimize Bottom Bar Button */}
              <button
                onClick={() => setIsBottomBarVisible(false)}
                className="flex items-center space-x-1 rounded bg-slate-800 hover:bg-slate-700 px-2 py-2 text-xs font-medium text-slate-400 hover:text-slate-200 border border-slate-700 transition-colors"
                title="Minimize Bottom Tab (Toolbar) (Shortcut: B)"
              >
                <ChevronDown className="w-4 h-4" />
                <span className="hidden xl:inline text-[11px]">Hide Bottom</span>
              </button>

              <button
                onClick={onBackToResults}
                className="rounded bg-slate-800 hover:bg-slate-700 px-2.5 py-2 text-xs font-medium text-slate-300 border border-slate-700 hidden lg:inline"
              >
                Exit Review
              </button>
            </div>
          </footer>
        ) : (
          /* Floating Pill when Bottom Tab is minimized */
          <div className="fixed bottom-3 left-1/2 -translate-x-1/2 z-40 flex items-center space-x-2.5 rounded-full bg-slate-900/95 text-slate-100 px-4 py-1.5 shadow-2xl border border-slate-700 backdrop-blur-md text-xs animate-in fade-in duration-200">
            <button
              onClick={handlePrev}
              disabled={isFirst}
              className="flex items-center space-x-1 rounded-full bg-slate-800 hover:bg-slate-700 p-1.5 text-slate-200 disabled:opacity-30 disabled:hover:bg-slate-800 transition-colors"
              title="Previous Question (Left Arrow)"
            >
              <ChevronLeft className="w-4 h-4" />
            </button>

            <span className="font-mono font-bold text-white px-1">
              {currentGlobalIndex + 1} / {allQuestions.length}
            </span>

            <button
              onClick={handleNext}
              disabled={isLast}
              className="flex items-center space-x-1 rounded-full bg-blue-600 hover:bg-blue-500 p-1.5 text-white disabled:opacity-30 disabled:hover:bg-blue-600 transition-colors"
              title="Next Question (Right Arrow)"
            >
              <ChevronRight className="w-4 h-4" />
            </button>

            {metrics.incorrect > 0 && (
              <button
                onClick={jumpToNextIncorrect}
                className="p-1 rounded text-rose-300 hover:text-rose-200 hover:bg-slate-800 transition-colors"
                title="Jump to Next Mistake"
              >
                <XCircle className="w-3.5 h-3.5" />
              </button>
            )}

            <div className="h-3 w-px bg-slate-700" />

            {/* Restore Bottom Bar Button */}
            <button
              onClick={() => setIsBottomBarVisible(true)}
              className="flex items-center space-x-1 text-[11px] text-slate-400 hover:text-slate-200 transition-colors"
              title="Restore Bottom Tab (Toolbar) (Shortcut: B)"
            >
              <ChevronUp className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">Show Bottom</span>
            </button>
          </div>
        )}

        {/* Financial Calculator Modal Panel */}
        <FinancialCalculator
          isOpen={isCalculatorOpen}
          onClose={() => setIsCalculatorOpen(false)}
        />
      </div>
    );
  }

  // ==========================================
  // VIEW MODE: LIST VIEW (Continuous Scroll)
  // ==========================================
  return (
    <div className="min-h-screen bg-slate-50 py-8 px-4 sm:px-6 lg:px-8 text-slate-900">
      <div className="mx-auto max-w-5xl space-y-6">
        {/* Top Header Card */}
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 border-b border-slate-200 pb-4 bg-white p-6 rounded-xl border border-slate-300 shadow-2xs">
          <div className="flex items-center space-x-3">
            <button
              onClick={onBackToResults}
              className="rounded-lg border border-slate-300 bg-white p-2 text-slate-600 hover:bg-slate-50 hover:text-slate-900 transition-colors"
              title="Return to Results"
            >
              <ArrowLeft className="w-5 h-5" />
            </button>
            <div>
              <h1 className="text-xl font-bold text-slate-900 sm:text-2xl">
                Question Review & Pedagogical Explanations
              </h1>
              <p className="text-xs text-slate-500">
                Detailed step-by-step solutions and distractor rationales
              </p>
            </div>
          </div>

          <div className="flex items-center space-x-2">
            {/* View Mode Switcher */}
            <div className="flex items-center bg-slate-100 p-0.5 rounded-lg border border-slate-200 text-xs">
              <button
                onClick={() => setViewMode('cbt')}
                className="flex items-center space-x-1 px-3 py-1.5 rounded text-slate-700 hover:text-slate-900 font-medium"
              >
                <Sliders className="w-3.5 h-3.5" />
                <span>CBT Simulator</span>
              </button>
              <button
                onClick={() => setViewMode('list')}
                className="flex items-center space-x-1 px-3 py-1.5 rounded bg-blue-600 text-white font-bold shadow-xs"
              >
                <LayoutList className="w-3.5 h-3.5" />
                <span>List View</span>
              </button>
            </div>

            <span className="rounded bg-slate-100 px-3 py-1.5 font-bold text-xs font-mono text-slate-700 border border-slate-200">
              Showing {filteredQuestions.length} of {allQuestions.length}
            </span>
          </div>
        </div>

        {/* Filter Controls Bar */}
        <div className="rounded-xl border border-slate-300 bg-white p-4 shadow-2xs space-y-3">
          {/* Status Tabs */}
          <div className="flex flex-wrap gap-1.5 text-xs font-semibold">
            {[
              { id: 'ALL' as FilterStatus, label: 'All Questions', count: metrics.total },
              { id: 'CORRECT' as FilterStatus, label: 'Correct', count: metrics.correct, color: 'text-emerald-700' },
              { id: 'INCORRECT' as FilterStatus, label: 'Incorrect', count: metrics.incorrect, color: 'text-rose-700' },
              { id: 'UNANSWERED' as FilterStatus, label: 'Unanswered', count: metrics.unanswered, color: 'text-amber-700' },
              { id: 'MARKED' as FilterStatus, label: 'Marked', count: metrics.marked, color: 'text-amber-600' },
              { id: 'SLOW' as FilterStatus, label: 'Slow (>100s)' }
            ].map(tab => (
              <button
                key={tab.id}
                onClick={() => setStatusFilter(tab.id)}
                className={`rounded-lg px-3 py-1.5 transition-colors ${
                  statusFilter === tab.id
                    ? 'bg-blue-600 text-white shadow-xs'
                    : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
                }`}
              >
                <span>{tab.label}</span>
                {tab.count !== undefined && (
                  <span className="ml-1.5 font-mono text-[11px] opacity-80">({tab.count})</span>
                )}
              </button>
            ))}
          </div>

          {/* Search & Topic Selector */}
          <div className="flex flex-col sm:flex-row gap-3 pt-2 border-t border-slate-100">
            <div className="relative flex-1">
              <Search className="absolute left-3 top-2.5 w-4 h-4 text-slate-400" />
              <input
                type="text"
                placeholder="Search question text, formulas, or explanation keywords..."
                value={searchQuery}
                onChange={e => setSearchQuery(e.target.value)}
                className="w-full rounded-lg border border-slate-300 bg-slate-50/50 pl-9 pr-3 py-1.5 text-xs text-slate-900 placeholder:text-slate-400 focus:border-blue-500 focus:bg-white focus:outline-hidden"
              />
            </div>

            <select
              value={topicFilter}
              onChange={e => setTopicFilter(e.target.value as CFATopic | 'ALL')}
              className="rounded-lg border border-slate-300 bg-slate-50/50 px-3 py-1.5 text-xs text-slate-800 focus:border-blue-500 focus:bg-white focus:outline-hidden"
            >
              <option value="ALL">All 10 CFA Topics</option>
              {ALL_TOPICS.map(topic => (
                <option key={topic} value={topic}>
                  {topic}
                </option>
              ))}
            </select>
          </div>
        </div>

        {/* Questions Review List */}
        <div className="space-y-6">
          {filteredQuestions.length === 0 ? (
            <div className="rounded-xl border border-slate-300 bg-white p-12 text-center text-slate-500">
              <BookOpen className="mx-auto w-8 h-8 text-slate-400 mb-2" />
              <div className="text-sm font-semibold text-slate-700">No questions match your filter criteria.</div>
              <button
                onClick={() => {
                  setStatusFilter('ALL');
                  setTopicFilter('ALL');
                  setSearchQuery('');
                }}
                className="mt-3 text-xs text-blue-600 font-semibold hover:underline"
              >
                Reset All Filters
              </button>
            </div>
          ) : (
            filteredQuestions.map(question => {
              const globalIdx = allQuestions.findIndex(q => q.id === question.id);
              const userAns = allAnswers[question.id];
              const isAttempted = userAns !== undefined;
              const isQuestionCorrect = isAttempted && userAns === question.correctAnswer;
              const isQuestionMarked = !!allMarked[question.id];
              const timeSpentSec = Math.round((allTiming[question.id]?.totalTimeSpentMs || 0) / 1000);

              return (
                <div
                  key={question.id}
                  className={`rounded-xl border bg-white p-6 shadow-xs transition-shadow ${
                    isQuestionCorrect
                      ? 'border-slate-300'
                      : isAttempted
                      ? 'border-rose-300/80 bg-rose-50/10'
                      : 'border-amber-300/80 bg-amber-50/10'
                  }`}
                >
                  {/* Question Card Header */}
                  <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-3 mb-4">
                    <div className="flex items-center space-x-2">
                      <span className="text-sm font-bold text-slate-900 font-mono">
                        Question {globalIdx + 1}
                      </span>
                      <span className="rounded bg-slate-100 px-2.5 py-0.5 text-xs font-semibold text-slate-700 border border-slate-200">
                        {question.topic}
                      </span>
                      {question.subtopic && (
                        <span className="hidden text-xs text-slate-500 font-medium sm:inline">
                          • {question.subtopic}
                        </span>
                      )}
                    </div>

                    <div className="flex items-center space-x-2">
                      {/* Jump to CBT View for this Question */}
                      <button
                        onClick={() => {
                          const idx = filteredQuestions.findIndex(q => q.id === question.id);
                          setCurrentFilteredIndex(idx !== -1 ? idx : 0);
                          setViewMode('cbt');
                        }}
                        className="rounded border border-blue-200 bg-blue-50 px-2 py-0.5 text-[11px] font-bold text-blue-700 hover:bg-blue-100 transition-colors"
                        title="View in CBT Simulator Mode"
                      >
                        Open in CBT View
                      </button>

                      {/* Status Badge */}
                      {isQuestionCorrect ? (
                        <span className="inline-flex items-center space-x-1 rounded bg-emerald-100 px-2 py-0.5 text-xs font-bold text-emerald-800 border border-emerald-300">
                          <CheckCircle2 className="w-3.5 h-3.5" />
                          <span>Correct</span>
                        </span>
                      ) : isAttempted ? (
                        <span className="inline-flex items-center space-x-1 rounded bg-rose-100 px-2 py-0.5 text-xs font-bold text-rose-800 border border-rose-300">
                          <XCircle className="w-3.5 h-3.5" />
                          <span>Incorrect</span>
                        </span>
                      ) : (
                        <span className="inline-flex items-center space-x-1 rounded bg-amber-100 px-2 py-0.5 text-xs font-bold text-amber-800 border border-amber-300">
                          <AlertCircle className="w-3.5 h-3.5" />
                          <span>Unanswered</span>
                        </span>
                      )}

                      {/* Marked Badge */}
                      {isQuestionMarked && (
                        <span className="inline-flex items-center space-x-0.5 rounded bg-amber-50 px-2 py-0.5 text-xs font-semibold text-amber-800 border border-amber-200">
                          <Star className="w-3 h-3 fill-amber-500 text-amber-500" />
                          <span>Marked</span>
                        </span>
                      )}

                      {/* Time Spent */}
                      <span className="inline-flex items-center space-x-1 text-xs text-slate-500 font-mono">
                        <Clock className="w-3.5 h-3.5" />
                        <span>{timeSpentSec}s</span>
                      </span>
                    </div>
                  </div>

                  {/* Stem, Choices, Solution */}
                  {renderQuestionStem(question)}
                  {renderChoices(question)}
                  {renderSolutionBox(question)}
                </div>
              );
            })
          )}
        </div>
      </div>

      {/* Financial Calculator Modal Panel */}
      <FinancialCalculator
        isOpen={isCalculatorOpen}
        onClose={() => setIsCalculatorOpen(false)}
      />
    </div>
  );
};
