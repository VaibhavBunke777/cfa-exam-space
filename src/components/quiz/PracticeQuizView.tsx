import React, { useState, useEffect, useRef, useMemo, useCallback } from 'react';
import {
  Zap,
  ArrowLeft,
  ArrowRight,
  Play,
  RotateCcw,
  CheckCircle2,
  XCircle,
  Clock,
  Flame,
  Award,
  BookOpen,
  Layers,
  ChevronRight,
  ChevronLeft,
  ChevronDown,
  ChevronUp,
  Home,
  AlertCircle,
  Bookmark,
  Calculator,
  Trophy,
  Target,
  Sparkles,
  RefreshCw,
  Sliders,
  Check,
  BarChart3,
  ShieldCheck,
  Trash2,
  Search,
  ListOrdered
} from 'lucide-react';
import {
  ALL_TOPICS,
  CFATopic,
  ChoiceKey,
  Question,
  QuestionAttemptRecord,
  QuestionBankProgressStats,
  QuestionDifficulty,
  QuestionPoolFilter
} from '../../types';
import { QuestionService } from '../../services/questionService';
import { StorageService } from '../../services/storageService';
import { RandomizationService } from '../../services/randomizationService';
import { FormattedText } from '../common/MathRenderer';
import { DataTable } from '../common/DataTable';
import { FinancialChart } from '../common/FinancialChart';
import { OptionExplanationReview } from '../common/OptionExplanationReview';
import { FinancialCalculator } from '../calculator/FinancialCalculator';

interface PracticeQuizViewProps {
  onBackToHome: () => void;
  initialQuestionCount?: number;
  initialTopic?: CFATopic;
  initialMode?: 'QUIZ' | 'REVISION';
}

type QuizPhase = 'CONFIG' | 'ACTIVE' | 'RESULTS' | 'REVISION';

export const PracticeQuizView: React.FC<PracticeQuizViewProps> = ({
  onBackToHome,
  initialQuestionCount = 20,
  initialTopic,
  initialMode = 'QUIZ'
}) => {
  // All questions in master bank (2,810 questions in canonical sequence)
  const masterQuestions = useMemo(() => QuestionService.getAllQuestions(), []);

  // Persistent Question History and Progress Stats
  const [questionHistory, setQuestionHistory] = useState<Record<string, QuestionAttemptRecord>>(() =>
    StorageService.getQuestionHistory()
  );
  const [bankStats, setBankStats] = useState<QuestionBankProgressStats>(() =>
    StorageService.getQuestionBankProgressStats()
  );
  const [isTopicCoverageExpanded, setIsTopicCoverageExpanded] = useState<boolean>(false);
  const [summaryDistinctionTab, setSummaryDistinctionTab] = useState<'ALL' | 'MOCKS' | 'QUIZ'>('ALL');

  // Phase
  const [phase, setPhase] = useState<QuizPhase>(initialMode === 'REVISION' ? 'REVISION' : 'CONFIG');

  // Configuration States
  const [questionCount, setQuestionCount] = useState<number>(initialQuestionCount);
  const [customCountInput, setCustomCountInput] = useState<string>(initialQuestionCount.toString());
  const [selectedTopics, setSelectedTopics] = useState<CFATopic[]>(
    initialTopic ? [initialTopic] : []
  );
  const [selectedDifficulty, setSelectedDifficulty] = useState<QuestionDifficulty | 'Mixed'>('Mixed');
  const [sourceFilter, setSourceFilter] = useState<'ALL' | 'MOCKS_ONLY' | 'CURRICULUM_ONLY'>('ALL');
  const [poolFilter, setPoolFilter] = useState<QuestionPoolFilter>('UNATTEMPTED_ONLY');
  const [autoAdvanceDelay, setAutoAdvanceDelay] = useState<number>(0); // 0 = manual, 3, 5, 8 seconds
  const [randomizeChoices, setRandomizeChoices] = useState<boolean>(false);

  // Linear Revision States
  const [revisionFilter, setRevisionFilter] = useState<'ALL' | 'MOCKS' | 'QUIZ' | 'INCORRECT' | 'FLAGGED'>('ALL');
  const [revisionTopic, setRevisionTopic] = useState<CFATopic | 'ALL'>('ALL');
  const [revisionIndex, setRevisionIndex] = useState<number>(0);
  const [revisionSort, setRevisionSort] = useState<'CANONICAL' | 'INCORRECT_FIRST' | 'TOPIC'>('CANONICAL');
  const [revisionSearch, setRevisionSearch] = useState<string>('');
  const [retestAnswers, setRetestAnswers] = useState<Record<string, ChoiceKey>>({});
  const [isRevisionNavigatorOpen, setIsRevisionNavigatorOpen] = useState<boolean>(false);
  const [revisionJumpInput, setRevisionJumpInput] = useState<string>('1');

  // Refresh bank stats on phase change
  useEffect(() => {
    setQuestionHistory(StorageService.getQuestionHistory());
    setBankStats(StorageService.getQuestionBankProgressStats());
  }, [phase]);

  // Active Quiz States
  const [quizQuestions, setQuizQuestions] = useState<Question[]>([]);
  const [currentIndex, setCurrentIndex] = useState<number>(0);
  const [userAnswers, setUserAnswers] = useState<Record<string, ChoiceKey>>({});
  const [questionTimes, setQuestionTimes] = useState<Record<string, number>>({});
  const [flaggedQuestions, setFlaggedQuestions] = useState<Record<string, boolean>>({});
  const [streak, setStreak] = useState<number>(0);
  const [bestStreak, setBestStreak] = useState<number>(0);
  const [totalQuizTimeSec, setTotalQuizTimeSec] = useState<number>(0);

  // Auto-advance countdown timer
  const [countdown, setCountdown] = useState<number | null>(null);
  const [isCountdownPaused, setIsCountdownPaused] = useState<boolean>(false);

  // Modals & Panels
  const [isCalculatorOpen, setIsCalculatorOpen] = useState<boolean>(false);
  const [isNavigatorOpen, setIsNavigatorOpen] = useState<boolean>(false);
  const [showExitModal, setShowExitModal] = useState<boolean>(false);

  // Results Review Filter
  const [reviewFilter, setReviewFilter] = useState<'ALL' | 'INCORRECT' | 'FLAGGED'>('ALL');
  const [expandedReviewIds, setExpandedReviewIds] = useState<Record<string, boolean>>({});

  // Question timing ref
  const questionStartTime = useRef<number>(Date.now());
  const questionContainerRef = useRef<HTMLDivElement>(null);

  // Available matching question counts in pool broken down by filter
  const poolCounts = useMemo(() => {
    let pool = masterQuestions;

    if (sourceFilter === 'MOCKS_ONLY') {
      pool = pool.filter(q => q.id.startsWith('MOCK'));
    } else if (sourceFilter === 'CURRICULUM_ONLY') {
      pool = pool.filter(q => !q.id.startsWith('MOCK'));
    }

    if (selectedTopics.length > 0) {
      const topicSet = new Set(selectedTopics);
      pool = pool.filter(q => topicSet.has(q.topic));
    }

    if (selectedDifficulty !== 'Mixed') {
      pool = pool.filter(q => q.difficulty === selectedDifficulty);
    }

    const unattempted = pool.filter(q => !questionHistory[q.id]).length;
    const incorrect = pool.filter(q => questionHistory[q.id] && questionHistory[q.id].lastOutcome === 'INCORRECT').length;
    const attempted = pool.filter(q => !!questionHistory[q.id]).length;
    const all = pool.length;

    return { unattempted, incorrect, attempted, all };
  }, [masterQuestions, sourceFilter, selectedTopics, selectedDifficulty, questionHistory]);

  const matchingPoolCount = useMemo(() => {
    if (poolFilter === 'UNATTEMPTED_ONLY') return poolCounts.unattempted;
    if (poolFilter === 'INCORRECT_ONLY') return poolCounts.incorrect;
    if (poolFilter === 'ATTEMPTED_ONLY') return poolCounts.attempted;
    return poolCounts.all;
  }, [poolFilter, poolCounts]);

  // Adjust questionCount when pool size changes
  useEffect(() => {
    if (matchingPoolCount > 0 && questionCount > matchingPoolCount) {
      setQuestionCount(matchingPoolCount);
      setCustomCountInput(matchingPoolCount.toString());
    }
  }, [matchingPoolCount, questionCount]);

  // Handle Count Preset Selection
  const handleSelectCountPreset = (n: number) => {
    const clamped = Math.min(n, matchingPoolCount || 1);
    setQuestionCount(clamped);
    setCustomCountInput(clamped.toString());
  };

  // Handle Custom Count Input Change
  const handleCustomCountChange = (val: string) => {
    setCustomCountInput(val);
    const parsed = parseInt(val, 10);
    if (!isNaN(parsed) && parsed > 0) {
      const clamped = Math.min(parsed, matchingPoolCount || 1);
      setQuestionCount(clamped);
    }
  };

  // Reset Question Attempt History
  const handleResetQuestionHistory = () => {
    if (window.confirm('Are you sure you want to reset your Question Bank attempt history? All 2,810 questions will be marked as fresh/unattempted.')) {
      StorageService.clearQuestionHistory();
      setQuestionHistory({});
      setBankStats(StorageService.getQuestionBankProgressStats());
    }
  };

  // Toggle Topic Selection
  const handleToggleTopic = (topic: CFATopic) => {
    setSelectedTopics(prev => {
      if (prev.includes(topic)) {
        return prev.filter(t => t !== topic);
      } else {
        return [...prev, topic];
      }
    });
  };

  const handleSelectAllTopics = () => setSelectedTopics([]);
  const handleClearAllTopics = () => setSelectedTopics([]);

  // Launch Quiz with Config
  const handleStartQuiz = (overrideQuestions?: Question[]) => {
    let questionsToUse: Question[] = [];

    if (overrideQuestions && overrideQuestions.length > 0) {
      questionsToUse = overrideQuestions;
    } else {
      const includeMocks = sourceFilter !== 'CURRICULUM_ONLY';
      const includeCurriculum = sourceFilter !== 'MOCKS_ONLY';

      questionsToUse = RandomizationService.buildPracticeQuizQuestions(masterQuestions, {
        questionCount,
        topics: selectedTopics.length > 0 ? selectedTopics : undefined,
        difficulty: selectedDifficulty,
        randomizeChoices,
        includeMocks,
        includeCurriculum,
        poolFilter,
        questionHistory
      });
    }

    if (questionsToUse.length === 0) {
      alert('No questions match your selected filters. Please adjust your criteria.');
      return;
    }

    setQuizQuestions(questionsToUse);
    setCurrentIndex(0);
    setUserAnswers({});
    setQuestionTimes({});
    setFlaggedQuestions({});
    setStreak(0);
    setBestStreak(0);
    setTotalQuizTimeSec(0);
    setCountdown(null);
    setIsCountdownPaused(false);
    questionStartTime.current = Date.now();
    setPhase('ACTIVE');
  };

  // Handle Retake Entire Quiz
  const handleRetakeQuiz = () => {
    setCurrentIndex(0);
    setUserAnswers({});
    setQuestionTimes({});
    setFlaggedQuestions({});
    setStreak(0);
    setBestStreak(0);
    setTotalQuizTimeSec(0);
    setCountdown(null);
    setIsCountdownPaused(false);
    questionStartTime.current = Date.now();
    setPhase('ACTIVE');
  };

  // Handle Practice Incorrect Questions Only
  const handlePracticeIncorrectOnly = () => {
    const incorrectQs = quizQuestions.filter(q => userAnswers[q.id] && userAnswers[q.id] !== q.correctAnswer);
    if (incorrectQs.length === 0) return;
    handleStartQuiz(RandomizationService.shuffleArray(incorrectQs));
  };

  // Record time when leaving a question
  const recordCurrentQuestionTime = useCallback(() => {
    const currentQ = quizQuestions[currentIndex];
    if (!currentQ) return;
    const now = Date.now();
    const elapsedSec = Math.max(1, Math.round((now - questionStartTime.current) / 1000));
    setQuestionTimes(prev => ({
      ...prev,
      [currentQ.id]: (prev[currentQ.id] || 0) + elapsedSec
    }));
    questionStartTime.current = now;
  }, [quizQuestions, currentIndex]);

  // Answer Selection (Immediate Reveal Mechanic)
  const handleSelectOption = (choice: ChoiceKey) => {
    const currentQ = quizQuestions[currentIndex];
    if (!currentQ) return;

    // If already answered, do not overwrite first score attempt
    if (userAnswers[currentQ.id]) return;

    const isCorrect = choice === currentQ.correctAnswer;

    // Record answer in session state
    setUserAnswers(prev => ({
      ...prev,
      [currentQ.id]: choice
    }));

    // Record attempt permanently in Question History storage
    StorageService.recordQuestionAttempt(
      currentQ.id,
      isCorrect,
      choice,
      currentQ.topic,
      currentQ.difficulty
    );

    // Refresh history and stats immediately
    setQuestionHistory(StorageService.getQuestionHistory());
    setBankStats(StorageService.getQuestionBankProgressStats());

    // Update streak
    if (isCorrect) {
      setStreak(prev => {
        const next = prev + 1;
        setBestStreak(b => Math.max(b, next));
        return next;
      });
    } else {
      setStreak(0);
    }

    recordCurrentQuestionTime();

    // Trigger auto-advance if configured
    if (autoAdvanceDelay > 0) {
      setCountdown(autoAdvanceDelay);
      setIsCountdownPaused(false);
    }
  };

  // Countdown ticker for auto-advance
  useEffect(() => {
    if (countdown === null || isCountdownPaused || phase !== 'ACTIVE') return;

    if (countdown <= 0) {
      handleNext();
      setCountdown(null);
      return;
    }

    const timer = setTimeout(() => {
      setCountdown(prev => (prev !== null ? prev - 1 : null));
    }, 1000);

    return () => clearTimeout(timer);
  }, [countdown, isCountdownPaused, phase]);

  // Quiz active overall timer
  useEffect(() => {
    if (phase !== 'ACTIVE') return;
    const interval = setInterval(() => {
      setTotalQuizTimeSec(prev => prev + 1);
    }, 1000);
    return () => clearInterval(interval);
  }, [phase]);

  // Navigation: Next Question
  const handleNext = () => {
    recordCurrentQuestionTime();
    setCountdown(null);

    if (currentIndex < quizQuestions.length - 1) {
      setCurrentIndex(prev => prev + 1);
      questionStartTime.current = Date.now();
      if (questionContainerRef.current) {
        questionContainerRef.current.scrollTo({ top: 0, behavior: 'smooth' });
      }
    } else {
      setPhase('RESULTS');
    }
  };

  // Navigation: Previous Question
  const handlePrev = () => {
    recordCurrentQuestionTime();
    setCountdown(null);

    if (currentIndex > 0) {
      setCurrentIndex(prev => prev - 1);
      questionStartTime.current = Date.now();
      if (questionContainerRef.current) {
        questionContainerRef.current.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }
  };

  // Navigation: Jump to Question Index
  const handleJumpToQuestion = (targetIdx: number) => {
    if (targetIdx < 0 || targetIdx >= quizQuestions.length) return;
    recordCurrentQuestionTime();
    setCountdown(null);
    setCurrentIndex(targetIdx);
    questionStartTime.current = Date.now();
    setIsNavigatorOpen(false);
    if (questionContainerRef.current) {
      questionContainerRef.current.scrollTo({ top: 0, behavior: 'smooth' });
    }
  };

  // Toggle Flag / Bookmark for current question
  const handleToggleFlag = () => {
    const currentQ = quizQuestions[currentIndex];
    if (!currentQ) return;
    setFlaggedQuestions(prev => ({
      ...prev,
      [currentQ.id]: !prev[currentQ.id]
    }));
  };

  // Attempted questions in canonical 2,810 order for Linear Revision
  const attemptedQuestionsList = useMemo(() => {
    // masterQuestions is already arranged in canonical sequence (Mock 1 Q1 -> Mock 10 -> Curriculum Q1010)
    let list = masterQuestions.filter(q => !!questionHistory[q.id]);

    if (revisionFilter === 'MOCKS') {
      list = list.filter(q => questionHistory[q.id]?.attemptedInMock);
    } else if (revisionFilter === 'QUIZ') {
      list = list.filter(q => questionHistory[q.id]?.attemptedInPracticeQuiz);
    } else if (revisionFilter === 'INCORRECT') {
      list = list.filter(q => questionHistory[q.id]?.lastOutcome === 'INCORRECT');
    } else if (revisionFilter === 'FLAGGED') {
      list = list.filter(q => !!flaggedQuestions[q.id]);
    }

    if (revisionTopic !== 'ALL') {
      list = list.filter(q => q.topic === revisionTopic);
    }

    if (revisionSearch.trim()) {
      const q = revisionSearch.toLowerCase().trim();
      list = list.filter(item =>
        item.id.toLowerCase().includes(q) ||
        item.questionText.toLowerCase().includes(q) ||
        item.topic.toLowerCase().includes(q) ||
        (item.subtopic && item.subtopic.toLowerCase().includes(q))
      );
    }

    if (revisionSort === 'INCORRECT_FIRST') {
      list = [...list].sort((a, b) => {
        const aInc = questionHistory[a.id]?.lastOutcome === 'INCORRECT' ? 1 : 0;
        const bInc = questionHistory[b.id]?.lastOutcome === 'INCORRECT' ? 1 : 0;
        return bInc - aInc;
      });
    } else if (revisionSort === 'TOPIC') {
      list = [...list].sort((a, b) => a.topic.localeCompare(b.topic));
    }

    return list;
  }, [masterQuestions, questionHistory, revisionFilter, revisionTopic, revisionSearch, revisionSort, flaggedQuestions]);

  // Adjust revision index if list size changes
  useEffect(() => {
    if (attemptedQuestionsList.length > 0 && revisionIndex >= attemptedQuestionsList.length) {
      setRevisionIndex(attemptedQuestionsList.length - 1);
    }
    setRevisionJumpInput((revisionIndex + 1).toString());
  }, [attemptedQuestionsList.length, revisionIndex]);

  // Linear Navigation handlers
  const handlePrevRevision = () => {
    if (revisionIndex > 0) {
      setRevisionIndex(prev => prev - 1);
      if (questionContainerRef.current) {
        questionContainerRef.current.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }
  };

  const handleNextRevision = () => {
    if (revisionIndex < attemptedQuestionsList.length - 1) {
      setRevisionIndex(prev => prev + 1);
      if (questionContainerRef.current) {
        questionContainerRef.current.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }
  };

  const handleJumpToRevision = (idx: number) => {
    if (idx >= 0 && idx < attemptedQuestionsList.length) {
      setRevisionIndex(idx);
      setIsRevisionNavigatorOpen(false);
      if (questionContainerRef.current) {
        questionContainerRef.current.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }
  };

  const handleRetestOption = (choice: ChoiceKey) => {
    const q = attemptedQuestionsList[revisionIndex];
    if (!q) return;
    const isCorrect = choice === q.correctAnswer;
    setRetestAnswers(prev => ({
      ...prev,
      [q.id]: choice
    }));
    StorageService.recordQuestionAttempt(
      q.id,
      isCorrect,
      choice,
      q.topic,
      q.difficulty,
      'PRACTICE_QUIZ'
    );
    setQuestionHistory(StorageService.getQuestionHistory());
    setBankStats(StorageService.getQuestionBankProgressStats());
  };

  const handleToggleRevisionFlag = () => {
    const q = attemptedQuestionsList[revisionIndex];
    if (!q) return;
    setFlaggedQuestions(prev => ({
      ...prev,
      [q.id]: !prev[q.id]
    }));
  };

  // Keyboard shortcut listener
  useEffect(() => {
    if (phase !== 'ACTIVE' && phase !== 'REVISION') return;

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement) {
        return;
      }
      if (e.metaKey || e.ctrlKey || e.altKey) return;

      if (phase === 'ACTIVE') {
        const currentQ = quizQuestions[currentIndex];
        const hasAnswered = currentQ && !!userAnswers[currentQ.id];

        if (!hasAnswered) {
          if (e.key === 'a' || e.key === 'A' || e.key === '1') {
            handleSelectOption('A');
          } else if (e.key === 'b' || e.key === 'B' || e.key === '2') {
            handleSelectOption('B');
          } else if (e.key === 'c' || e.key === 'C' || e.key === '3') {
            handleSelectOption('C');
          }
        } else {
          // When answered, Enter or Space or Right Arrow advances to next
          if (e.key === 'Enter' || e.key === ' ' || e.key === 'ArrowRight') {
            e.preventDefault();
            handleNext();
          }
        }

        if (e.key === 'ArrowLeft') {
          handlePrev();
        } else if (e.key === 'f' || e.key === 'F' || e.key === 'm' || e.key === 'M') {
          handleToggleFlag();
        } else if (e.key === 'Escape') {
          if (isCalculatorOpen) setIsCalculatorOpen(false);
          if (isNavigatorOpen) setIsNavigatorOpen(false);
        }
      } else if (phase === 'REVISION') {
        if (e.key === 'ArrowLeft') {
          handlePrevRevision();
        } else if (e.key === 'ArrowRight') {
          handleNextRevision();
        } else if (e.key === 'f' || e.key === 'F' || e.key === 'm' || e.key === 'M') {
          handleToggleRevisionFlag();
        } else if (e.key === 'Escape') {
          if (isCalculatorOpen) setIsCalculatorOpen(false);
          if (isRevisionNavigatorOpen) setIsRevisionNavigatorOpen(false);
        }
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [phase, currentIndex, quizQuestions, userAnswers, isCalculatorOpen, isNavigatorOpen, isRevisionNavigatorOpen, revisionIndex, attemptedQuestionsList]);

  // Format seconds to mm:ss or hh:mm:ss
  const formatTime = (secs: number) => {
    const m = Math.floor(secs / 60);
    const s = secs % 60;
    if (m >= 60) {
      const h = Math.floor(m / 60);
      const remM = m % 60;
      return `${h}h ${remM}m ${s < 10 ? '0' : ''}${s}s`;
    }
    return `${m}:${s < 10 ? '0' : ''}${s}`;
  };

  // Score Calculation
  const scoreStats = useMemo(() => {
    const total = quizQuestions.length;
    const answeredKeys = Object.keys(userAnswers);
    const answeredCount = answeredKeys.length;
    let correctCount = 0;
    let incorrectCount = 0;

    quizQuestions.forEach(q => {
      const ans = userAnswers[q.id];
      if (ans) {
        if (ans === q.correctAnswer) {
          correctCount++;
        } else {
          incorrectCount++;
        }
      }
    });

    const accuracyPct = answeredCount > 0 ? Math.round((correctCount / answeredCount) * 100) : 0;
    const totalScorePct = total > 0 ? Math.round((correctCount / total) * 100) : 0;

    return {
      total,
      answeredCount,
      correctCount,
      incorrectCount,
      accuracyPct,
      totalScorePct
    };
  }, [quizQuestions, userAnswers]);

  // Topic Breakdown for Results
  const topicStats = useMemo(() => {
    const map: Record<string, { total: number; correct: number; incorrect: number }> = {};
    quizQuestions.forEach(q => {
      if (!map[q.topic]) {
        map[q.topic] = { total: 0, correct: 0, incorrect: 0 };
      }
      map[q.topic].total++;
      const ans = userAnswers[q.id];
      if (ans) {
        if (ans === q.correctAnswer) {
          map[q.topic].correct++;
        } else {
          map[q.topic].incorrect++;
        }
      }
    });

    return Object.entries(map).map(([topic, data]) => ({
      topic: topic as CFATopic,
      total: data.total,
      correct: data.correct,
      incorrect: data.incorrect,
      accuracyPct: data.total > 0 ? Math.round((data.correct / data.total) * 100) : 0
    })).sort((a, b) => b.total - a.total);
  }, [quizQuestions, userAnswers]);

  // Difficulty Breakdown for Results
  const difficultyStats = useMemo(() => {
    const map: Record<string, { total: number; correct: number }> = {
      Easy: { total: 0, correct: 0 },
      Medium: { total: 0, correct: 0 },
      Hard: { total: 0, correct: 0 }
    };
    quizQuestions.forEach(q => {
      if (map[q.difficulty]) {
        map[q.difficulty].total++;
        if (userAnswers[q.id] === q.correctAnswer) {
          map[q.difficulty].correct++;
        }
      }
    });
    return map;
  }, [quizQuestions, userAnswers]);

  // Current Question in Active Mode
  const currentQ = quizQuestions[currentIndex];
  const hasAnsweredCurrent = currentQ ? !!userAnswers[currentQ.id] : false;

  // ----------------------------------------------------------------------------------
  // RENDER: 1. QUIZ CONFIGURATION SCREEN
  // ----------------------------------------------------------------------------------
  if (phase === 'CONFIG') {
    return (
      <div className="min-h-screen bg-slate-900 text-slate-100 flex flex-col font-sans">
        {/* Top Header */}
        <header className="border-b border-slate-800 bg-slate-950/80 backdrop-blur-md px-6 py-4 sticky top-0 z-30 shadow-md">
          <div className="mx-auto flex max-w-6xl items-center justify-between">
            <div className="flex items-center space-x-3">
              <button
                onClick={onBackToHome}
                className="flex items-center space-x-1.5 rounded-lg border border-slate-700 bg-slate-800/80 px-3 py-1.5 text-xs font-semibold text-slate-200 hover:bg-slate-700 hover:text-white transition-colors cursor-pointer"
              >
                <ArrowLeft className="w-4 h-4" />
                <span>Return to Portal</span>
              </button>
              <div className="flex items-center space-x-2">
                <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-gradient-to-br from-amber-500 to-orange-600 text-white font-bold shadow-xs">
                  <Zap className="w-4 h-4 fill-white" />
                </div>
                <h1 className="text-base sm:text-lg font-black tracking-tight text-white">
                  Rapid Practice & Learn Quiz
                </h1>
              </div>
            </div>

            <div className="flex items-center space-x-2 text-xs text-slate-400 font-mono">
              <span className="inline-flex items-center space-x-1 rounded-full bg-emerald-950/80 text-emerald-300 border border-emerald-800/60 px-2.5 py-0.5">
                <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse" />
                <span>{masterQuestions.length.toLocaleString()} Master Qs Available</span>
              </span>
            </div>
          </div>
        </header>

        {/* Main Configuration Form */}
        <main className="mx-auto max-w-4xl px-4 py-8 sm:px-6 space-y-8 flex-1">
          {/* Hero Banner */}
          <div className="relative overflow-hidden rounded-2xl border border-amber-500/30 bg-gradient-to-br from-slate-950 via-slate-900 to-amber-950/40 p-6 sm:p-8 shadow-xl">
            <div className="absolute top-0 right-0 -mt-6 -mr-6 w-48 h-48 bg-amber-500/10 rounded-full blur-3xl pointer-events-none" />
            <div className="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-6">
              <div className="space-y-2 max-w-xl">
                <div className="inline-flex items-center space-x-1.5 rounded-md bg-amber-500/20 px-2.5 py-0.5 text-xs font-bold text-amber-300 border border-amber-500/30">
                  <Sparkles className="w-3.5 h-3.5" />
                  <span>Instant Learning Experience</span>
                </div>
                <h2 className="text-2xl sm:text-3xl font-black text-white tracking-tight">
                  Practice & Learn at the Same Time
                </h2>
                <p className="text-sm text-slate-300 leading-relaxed">
                  Generate a custom quiz of any size from the master question bank. As soon as you click an option, the correct answer, step-by-step formula derivations, and option explanations are revealed immediately!
                </p>
              </div>

              <div className="flex flex-col sm:flex-row md:flex-col items-center gap-3 shrink-0">
                <button
                  onClick={() => handleStartQuiz()}
                  className="w-full sm:w-auto inline-flex items-center justify-center space-x-2 rounded-xl bg-gradient-to-r from-amber-500 to-orange-600 px-6 py-3.5 text-sm font-extrabold text-white shadow-lg hover:from-amber-400 hover:to-orange-500 hover:scale-[1.02] active:scale-[0.98] transition-all cursor-pointer"
                >
                  <Play className="w-4 h-4 fill-white" />
                  <span>Launch Quiz ({questionCount} Qs)</span>
                  <ArrowRight className="w-4 h-4" />
                </button>
                <span className="text-xs text-slate-400 text-center font-mono">
                  {matchingPoolCount.toLocaleString()} matching questions
                </span>
              </div>
            </div>
          </div>

          {/* Configuration Cards Grid */}
          <div className="space-y-6">
            {/* Card 1: Master Question Bank Progress Dashboard Card */}
            <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-5 sm:p-6 space-y-5 shadow-lg">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div className="flex items-center space-x-2.5">
                  <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                    <BarChart3 className="w-4 h-4" />
                  </div>
                  <div>
                    <h3 className="text-base font-black text-white tracking-tight flex items-center space-x-2">
                      <span>2,810 Question Bank Progress Tracker</span>
                    </h3>
                    <p className="text-xs text-slate-400">
                      Persistent history across all 10 Full Mocks (1,800 Qs) & Curriculum (1,010 Qs)
                    </p>
                  </div>
                </div>

                <div className="flex items-center space-x-2">
                  <button
                    type="button"
                    onClick={() => setIsTopicCoverageExpanded(!isTopicCoverageExpanded)}
                    className="flex items-center space-x-1.5 rounded-lg border border-slate-700 bg-slate-850 px-3 py-1.5 text-xs font-semibold text-slate-300 hover:bg-slate-800 hover:text-white transition-colors cursor-pointer"
                  >
                    <span>{isTopicCoverageExpanded ? 'Hide Topic Breakdown' : 'View Topic Breakdown'}</span>
                    {isTopicCoverageExpanded ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
                  </button>

                  {bankStats.totalAttempted > 0 && (
                    <button
                      type="button"
                      onClick={handleResetQuestionHistory}
                      className="flex items-center space-x-1 rounded-lg border border-rose-900/60 bg-rose-950/40 hover:bg-rose-900/60 px-2.5 py-1.5 text-xs font-semibold text-rose-300 transition-colors cursor-pointer"
                      title="Clear history and reset all questions to unattempted"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                      <span className="hidden sm:inline">Reset History</span>
                    </button>
                  )}
                </div>
              </div>

              {/* Source Distinction Selector Tabs */}
              <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
                <div className="flex rounded-lg bg-slate-900 p-1 border border-slate-800 text-xs font-bold">
                  <button
                    type="button"
                    onClick={() => setSummaryDistinctionTab('ALL')}
                    className={`px-3 py-1.5 rounded-md transition-all cursor-pointer ${
                      summaryDistinctionTab === 'ALL'
                        ? 'bg-amber-500 text-slate-950 shadow-sm'
                        : 'text-slate-400 hover:text-white'
                    }`}
                  >
                    All Questions ({bankStats.totalAttempted})
                  </button>
                  <button
                    type="button"
                    onClick={() => setSummaryDistinctionTab('MOCKS')}
                    className={`px-3 py-1.5 rounded-md transition-all cursor-pointer ${
                      summaryDistinctionTab === 'MOCKS'
                        ? 'bg-blue-600 text-white shadow-sm'
                        : 'text-slate-400 hover:text-white'
                    }`}
                  >
                    Mock Exams ({bankStats.mockStats.attempted})
                  </button>
                  <button
                    type="button"
                    onClick={() => setSummaryDistinctionTab('QUIZ')}
                    className={`px-3 py-1.5 rounded-md transition-all cursor-pointer ${
                      summaryDistinctionTab === 'QUIZ'
                        ? 'bg-emerald-600 text-white shadow-sm'
                        : 'text-slate-400 hover:text-white'
                    }`}
                  >
                    Practice Quiz ({bankStats.quizStats.attempted})
                  </button>
                </div>

                {bankStats.totalAttempted > 0 && (
                  <button
                    type="button"
                    onClick={() => {
                      setRevisionFilter(summaryDistinctionTab === 'MOCKS' ? 'MOCKS' : summaryDistinctionTab === 'QUIZ' ? 'QUIZ' : 'ALL');
                      setRevisionIndex(0);
                      setPhase('REVISION');
                    }}
                    className="inline-flex items-center space-x-1.5 rounded-lg border border-blue-500/80 bg-blue-950/80 hover:bg-blue-900/90 text-blue-200 px-3.5 py-1.5 text-xs font-bold transition-all shadow-xs cursor-pointer"
                    title="Visit all attempted questions linearly in sequence"
                  >
                    <BookOpen className="w-3.5 h-3.5 text-blue-400" />
                    <span>
                      Linear Revision ({summaryDistinctionTab === 'MOCKS' ? bankStats.mockStats.attempted : summaryDistinctionTab === 'QUIZ' ? bankStats.quizStats.attempted : bankStats.totalAttempted} Qs) →
                    </span>
                  </button>
                )}
              </div>

              {/* 4 Metric Summary Tiles */}
              <div className="grid grid-cols-2 lg:grid-cols-4 gap-3">
                {/* Total Attempted */}
                <div className="rounded-xl border border-slate-800 bg-slate-900/80 p-3.5 space-y-1">
                  <div className="flex items-center justify-between text-xs text-slate-400">
                    <span>
                      {summaryDistinctionTab === 'MOCKS' ? 'Mock Qs Attempted' : summaryDistinctionTab === 'QUIZ' ? 'Quiz Qs Attempted' : 'Total Attempted'}
                    </span>
                    <span className="font-mono font-bold text-amber-400">
                      {summaryDistinctionTab === 'MOCKS'
                        ? `${Math.round((bankStats.mockStats.attempted / 1800) * 100)}% of Mocks`
                        : summaryDistinctionTab === 'QUIZ'
                        ? `${Math.round((bankStats.quizStats.attempted / (bankStats.totalQuestions || 1)) * 100)}% Bank`
                        : `${Math.round((bankStats.totalAttempted / (bankStats.totalQuestions || 1)) * 100)}%`}
                    </span>
                  </div>
                  <div className="text-xl sm:text-2xl font-black font-mono text-white">
                    {summaryDistinctionTab === 'MOCKS'
                      ? bankStats.mockStats.attempted.toLocaleString()
                      : summaryDistinctionTab === 'QUIZ'
                      ? bankStats.quizStats.attempted.toLocaleString()
                      : bankStats.totalAttempted.toLocaleString()}
                    <span className="text-xs text-slate-500 font-normal">
                      {summaryDistinctionTab === 'MOCKS' ? ' / 1,800' : ' / 2,810'}
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-500">
                    {summaryDistinctionTab === 'MOCKS'
                      ? `${bankStats.bothCount} also practiced in quiz`
                      : summaryDistinctionTab === 'QUIZ'
                      ? `${bankStats.bothCount} also tested in mocks`
                      : 'Across Mocks and Practice Quizzes'}
                  </p>
                </div>

                {/* Got Right */}
                <div className="rounded-xl border border-emerald-900/50 bg-emerald-950/20 p-3.5 space-y-1">
                  <div className="flex items-center justify-between text-xs text-emerald-400">
                    <span className="flex items-center space-x-1">
                      <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                      <span>Got Right</span>
                    </span>
                    <span className="font-mono font-bold">
                      {summaryDistinctionTab === 'MOCKS'
                        ? `${bankStats.mockStats.accuracyPct}% Acc.`
                        : summaryDistinctionTab === 'QUIZ'
                        ? `${bankStats.quizStats.accuracyPct}% Acc.`
                        : `${bankStats.overallAccuracyPct}% Acc.`}
                    </span>
                  </div>
                  <div className="text-xl sm:text-2xl font-black font-mono text-emerald-300">
                    {summaryDistinctionTab === 'MOCKS'
                      ? bankStats.mockStats.correct.toLocaleString()
                      : summaryDistinctionTab === 'QUIZ'
                      ? bankStats.quizStats.correct.toLocaleString()
                      : bankStats.totalCorrect.toLocaleString()}
                  </div>
                  <p className="text-[11px] text-emerald-400/70">
                    Correct on last attempt
                  </p>
                </div>

                {/* Got Wrong */}
                <div className="rounded-xl border border-rose-900/50 bg-rose-950/20 p-3.5 space-y-1">
                  <div className="flex items-center justify-between text-xs text-rose-400">
                    <span className="flex items-center space-x-1">
                      <XCircle className="w-3.5 h-3.5 text-rose-400" />
                      <span>Got Wrong</span>
                    </span>
                    <span className="font-mono font-bold">
                      {summaryDistinctionTab === 'MOCKS'
                        ? `${bankStats.mockStats.attempted > 0 ? Math.round((bankStats.mockStats.incorrect / bankStats.mockStats.attempted) * 100) : 0}% Error`
                        : summaryDistinctionTab === 'QUIZ'
                        ? `${bankStats.quizStats.attempted > 0 ? Math.round((bankStats.quizStats.incorrect / bankStats.quizStats.attempted) * 100) : 0}% Error`
                        : `${bankStats.totalAttempted > 0 ? Math.round((bankStats.totalIncorrect / bankStats.totalAttempted) * 100) : 0}% Error`}
                    </span>
                  </div>
                  <div className="text-xl sm:text-2xl font-black font-mono text-rose-300">
                    {summaryDistinctionTab === 'MOCKS'
                      ? bankStats.mockStats.incorrect.toLocaleString()
                      : summaryDistinctionTab === 'QUIZ'
                      ? bankStats.quizStats.incorrect.toLocaleString()
                      : bankStats.totalIncorrect.toLocaleString()}
                  </div>
                  <p className="text-[11px] text-rose-400/70">
                    Needs targeted review & retry
                  </p>
                </div>

                {/* Unattempted / Fresh */}
                <div className="rounded-xl border border-blue-900/50 bg-blue-950/20 p-3.5 space-y-1">
                  <div className="flex items-center justify-between text-xs text-blue-400">
                    <span className="flex items-center space-x-1">
                      <Sparkles className="w-3.5 h-3.5 text-blue-400" />
                      <span>{summaryDistinctionTab === 'MOCKS' ? 'Mock Only Qs' : summaryDistinctionTab === 'QUIZ' ? 'Quiz Only Qs' : 'Fresh Questions'}</span>
                    </span>
                    <span className="font-mono font-bold">
                      {summaryDistinctionTab === 'MOCKS'
                        ? `${bankStats.mockOnlyCount} Qs`
                        : summaryDistinctionTab === 'QUIZ'
                        ? `${bankStats.quizOnlyCount} Qs`
                        : `${Math.round((bankStats.totalUnattempted / (bankStats.totalQuestions || 1)) * 100)}% Pool`}
                    </span>
                  </div>
                  <div className="text-xl sm:text-2xl font-black font-mono text-blue-300">
                    {summaryDistinctionTab === 'MOCKS'
                      ? (1800 - bankStats.mockStats.attempted).toLocaleString()
                      : summaryDistinctionTab === 'QUIZ'
                      ? bankStats.quizStats.attempted.toLocaleString()
                      : bankStats.totalUnattempted.toLocaleString()}
                  </div>
                  <p className="text-[11px] text-blue-400/70">
                    {summaryDistinctionTab === 'MOCKS'
                      ? 'Unattempted mock questions'
                      : summaryDistinctionTab === 'QUIZ'
                      ? 'Questions practiced via quiz'
                      : 'Available with 0% repeats'}
                  </p>
                </div>
              </div>

              {/* Progress Visual Bar */}
              <div className="space-y-1.5">
                <div className="flex justify-between text-[11px] text-slate-400 font-mono">
                  <span>
                    {summaryDistinctionTab === 'MOCKS'
                      ? `Mock Progress (${bankStats.mockStats.attempted} / 1,800 mock questions)`
                      : summaryDistinctionTab === 'QUIZ'
                      ? `Quiz Activity (${bankStats.quizStats.attempted} questions practiced)`
                      : `Bank Progress (${bankStats.totalAttempted} / ${bankStats.totalQuestions} questions explored)`}
                  </span>
                  <span>{bankStats.totalUnattempted} unattempted remaining</span>
                </div>
                <div className="h-2.5 w-full bg-slate-800 rounded-full overflow-hidden flex">
                  <div
                    className="bg-emerald-500 h-full transition-all duration-300"
                    style={{
                      width: `${summaryDistinctionTab === 'MOCKS'
                        ? (bankStats.mockStats.correct / 1800) * 100
                        : summaryDistinctionTab === 'QUIZ'
                        ? (bankStats.quizStats.correct / (bankStats.totalQuestions || 1)) * 100
                        : (bankStats.totalCorrect / (bankStats.totalQuestions || 1)) * 100}%`
                    }}
                    title="Correct"
                  />
                  <div
                    className="bg-rose-500 h-full transition-all duration-300"
                    style={{
                      width: `${summaryDistinctionTab === 'MOCKS'
                        ? (bankStats.mockStats.incorrect / 1800) * 100
                        : summaryDistinctionTab === 'QUIZ'
                        ? (bankStats.quizStats.incorrect / (bankStats.totalQuestions || 1)) * 100
                        : (bankStats.totalIncorrect / (bankStats.totalQuestions || 1)) * 100}%`
                    }}
                    title="Incorrect"
                  />
                </div>
                <div className="flex items-center space-x-4 text-[10px] text-slate-400 pt-0.5">
                  <span className="flex items-center space-x-1">
                    <span className="w-2 h-2 rounded-full bg-emerald-500" />
                    <span>
                      Correct ({summaryDistinctionTab === 'MOCKS' ? bankStats.mockStats.correct : summaryDistinctionTab === 'QUIZ' ? bankStats.quizStats.correct : bankStats.totalCorrect})
                    </span>
                  </span>
                  <span className="flex items-center space-x-1">
                    <span className="w-2 h-2 rounded-full bg-rose-500" />
                    <span>
                      Incorrect ({summaryDistinctionTab === 'MOCKS' ? bankStats.mockStats.incorrect : summaryDistinctionTab === 'QUIZ' ? bankStats.quizStats.incorrect : bankStats.totalIncorrect})
                    </span>
                  </span>
                  <span className="flex items-center space-x-1">
                    <span className="w-2 h-2 rounded-full bg-slate-700" />
                    <span>Unattempted ({bankStats.totalUnattempted})</span>
                  </span>
                </div>
              </div>

              {/* Expandable Topic-by-Topic Progress Table */}
              {isTopicCoverageExpanded && (
                <div className="pt-2 border-t border-slate-800 space-y-3 animate-in fade-in duration-200">
                  <div className="flex items-center justify-between text-xs font-bold text-slate-300">
                    <span>Topic-by-Topic Question Bank Breakdown with Mock vs Quiz Distinction</span>
                    <span className="text-[11px] font-mono text-slate-500">2,810 total</span>
                  </div>

                  <div className="overflow-x-auto rounded-xl border border-slate-850 bg-slate-900/60">
                    <table className="w-full text-left text-xs border-collapse">
                      <thead>
                        <tr className="border-b border-slate-800 bg-slate-950/80 text-slate-400 font-semibold text-[11px]">
                          <th className="py-2.5 px-3">CFA Topic</th>
                          <th className="py-2.5 px-2 text-center">Bank Total</th>
                          <th className="py-2.5 px-2 text-center text-blue-300">Mock Tested (✓ / ✗)</th>
                          <th className="py-2.5 px-2 text-center text-emerald-300">Quiz Practiced (✓ / ✗)</th>
                          <th className="py-2.5 px-2 text-center">Total Attempted</th>
                          <th className="py-2.5 px-2 text-center">Accuracy</th>
                          <th className="py-2.5 px-2 text-center text-blue-400">Fresh</th>
                          <th className="py-2.5 px-3">Progress</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-slate-850/80 font-mono">
                        {ALL_TOPICS.map(topic => {
                          const t = bankStats.topicStats[topic] || {
                            total: 0,
                            attempted: 0,
                            unattempted: 0,
                            correct: 0,
                            incorrect: 0,
                            accuracyPct: 0,
                            mockAttempted: 0,
                            mockCorrect: 0,
                            mockIncorrect: 0,
                            quizAttempted: 0,
                            quizCorrect: 0,
                            quizIncorrect: 0
                          };
                          return (
                            <tr key={topic} className="hover:bg-slate-850/40 transition-colors">
                              <td className="py-2 px-3 font-sans font-medium text-slate-200 truncate max-w-[180px]">
                                {topic}
                              </td>
                              <td className="py-2 px-2 text-center text-slate-400">{t.total}</td>
                              <td className="py-2 px-2 text-center text-blue-300">
                                {t.mockAttempted > 0 ? (
                                  <span>{t.mockAttempted} <span className="text-[10px] text-slate-400">({t.mockCorrect}✓/{t.mockIncorrect}✗)</span></span>
                                ) : (
                                  <span className="text-slate-600">—</span>
                                )}
                              </td>
                              <td className="py-2 px-2 text-center text-emerald-300">
                                {t.quizAttempted > 0 ? (
                                  <span>{t.quizAttempted} <span className="text-[10px] text-slate-400">({t.quizCorrect}✓/{t.quizIncorrect}✗)</span></span>
                                ) : (
                                  <span className="text-slate-600">—</span>
                                )}
                              </td>
                              <td className="py-2 px-2 text-center font-bold text-white">{t.attempted}</td>
                              <td className="py-2 px-2 text-center">
                                {t.attempted > 0 ? (
                                  <span className={`px-1.5 py-0.5 rounded text-[10px] font-bold ${
                                    t.accuracyPct >= 70 ? 'bg-emerald-950 text-emerald-300 border border-emerald-800' : 'bg-amber-950 text-amber-300 border border-amber-800'
                                  }`}>
                                    {t.accuracyPct}%
                                  </span>
                                ) : (
                                  <span className="text-slate-600">—</span>
                                )}
                              </td>
                              <td className="py-2 px-2 text-center font-bold text-blue-300">{t.unattempted}</td>
                              <td className="py-2 px-3 min-w-[100px]">
                                <div className="h-2 w-full bg-slate-800 rounded-full overflow-hidden flex">
                                  <div
                                    className="bg-emerald-500 h-full"
                                    style={{ width: `${t.total > 0 ? (t.correct / t.total) * 100 : 0}%` }}
                                  />
                                  <div
                                    className="bg-rose-500 h-full"
                                    style={{ width: `${t.total > 0 ? (t.incorrect / t.total) * 100 : 0}%` }}
                                  />
                                </div>
                              </td>
                            </tr>
                          );
                        })}
                      </tbody>
                    </table>
                  </div>
                </div>
              )}
            </div>

            {/* Card 2: Question Repeat Prevention & Targeting Card */}
            <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-5 sm:p-6 space-y-4 shadow-lg">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2.5">
                  <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-amber-500/20 text-amber-400 border border-amber-500/30">
                    <ShieldCheck className="w-4 h-4" />
                  </div>
                  <div>
                    <h3 className="text-base font-bold text-white">
                      2. Repeat Prevention & Question Targeting
                    </h3>
                    <p className="text-xs text-slate-400">
                      Control whether to draw exclusively fresh questions (0% repeats) or target previously missed questions
                    </p>
                  </div>
                </div>
              </div>

              {/* 3 Selectable Options */}
              <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
                {/* Option 1: Unattempted Only */}
                <button
                  type="button"
                  onClick={() => setPoolFilter('UNATTEMPTED_ONLY')}
                  className={`flex flex-col justify-between p-4 rounded-xl border text-left transition-all cursor-pointer ${
                    poolFilter === 'UNATTEMPTED_ONLY'
                      ? 'border-emerald-500 bg-emerald-950/40 text-emerald-200 ring-2 ring-emerald-500 shadow-md'
                      : 'border-slate-800 bg-slate-900/60 text-slate-300 hover:border-slate-700 hover:bg-slate-850'
                  }`}
                >
                  <div className="space-y-1.5">
                    <div className="flex items-center justify-between">
                      <span className="inline-flex items-center space-x-1.5 text-xs font-black">
                        <Sparkles className="w-3.5 h-3.5 text-emerald-400" />
                        <span>Fresh Questions Only</span>
                      </span>
                      <span className="rounded-full bg-emerald-900/80 text-emerald-300 border border-emerald-700 text-[10px] font-bold px-2 py-0.5">
                        0% Repeats
                      </span>
                    </div>
                    <p className="text-xs text-slate-300 leading-relaxed">
                      Only selects questions you have never attempted before. Guarantees fresh practice.
                    </p>
                  </div>

                  <div className="pt-3 mt-2 border-t border-slate-800/80 flex items-center justify-between font-mono text-xs">
                    <span className="text-slate-400">Matching Pool:</span>
                    <span className="font-bold text-emerald-400">
                      {poolCounts.unattempted.toLocaleString()} Qs
                    </span>
                  </div>
                </button>

                {/* Option 2: Incorrect Only */}
                <button
                  type="button"
                  onClick={() => setPoolFilter('INCORRECT_ONLY')}
                  className={`flex flex-col justify-between p-4 rounded-xl border text-left transition-all cursor-pointer ${
                    poolFilter === 'INCORRECT_ONLY'
                      ? 'border-rose-500 bg-rose-950/40 text-rose-200 ring-2 ring-rose-500 shadow-md'
                      : 'border-slate-800 bg-slate-900/60 text-slate-300 hover:border-slate-700 hover:bg-slate-850'
                  }`}
                >
                  <div className="space-y-1.5">
                    <div className="flex items-center justify-between">
                      <span className="inline-flex items-center space-x-1.5 text-xs font-black">
                        <XCircle className="w-3.5 h-3.5 text-rose-400" />
                        <span>Target Missed Qs</span>
                      </span>
                      <span className="rounded-full bg-rose-900/80 text-rose-300 border border-rose-700 text-[10px] font-bold px-2 py-0.5">
                        Weak Spots
                      </span>
                    </div>
                    <p className="text-xs text-slate-300 leading-relaxed">
                      Focus specifically on questions you answered incorrectly in previous quizzes or mocks.
                    </p>
                  </div>

                  <div className="pt-3 mt-2 border-t border-slate-800/80 flex items-center justify-between font-mono text-xs">
                    <span className="text-slate-400">Matching Pool:</span>
                    <span className="font-bold text-rose-400">
                      {poolCounts.incorrect.toLocaleString()} Qs
                    </span>
                  </div>
                </button>

                {/* Option 3: Entire Question Bank */}
                <button
                  type="button"
                  onClick={() => setPoolFilter('ALL')}
                  className={`flex flex-col justify-between p-4 rounded-xl border text-left transition-all cursor-pointer ${
                    poolFilter === 'ALL'
                      ? 'border-blue-500 bg-blue-950/40 text-blue-200 ring-2 ring-blue-500 shadow-md'
                      : 'border-slate-800 bg-slate-900/60 text-slate-300 hover:border-slate-700 hover:bg-slate-850'
                  }`}
                >
                  <div className="space-y-1.5">
                    <div className="flex items-center justify-between">
                      <span className="inline-flex items-center space-x-1.5 text-xs font-black">
                        <Layers className="w-3.5 h-3.5 text-blue-400" />
                        <span>Entire Question Bank</span>
                      </span>
                      <span className="rounded-full bg-slate-800 text-slate-300 border border-slate-700 text-[10px] font-bold px-2 py-0.5">
                        All 2,810
                      </span>
                    </div>
                    <p className="text-xs text-slate-300 leading-relaxed">
                      Randomly draw across the entire bank, combining both fresh and previously attempted questions.
                    </p>
                  </div>

                  <div className="pt-3 mt-2 border-t border-slate-800/80 flex items-center justify-between font-mono text-xs">
                    <span className="text-slate-400">Matching Pool:</span>
                    <span className="font-bold text-blue-400">
                      {poolCounts.all.toLocaleString()} Qs
                    </span>
                  </div>
                </button>
              </div>

              {/* Zero Matching Alert */}
              {matchingPoolCount === 0 && (
                <div className="rounded-xl border border-amber-800 bg-amber-950/40 p-4 text-xs text-amber-200 flex items-start space-x-3">
                  <AlertCircle className="w-4 h-4 text-amber-400 shrink-0 mt-0.5" />
                  <div className="space-y-1">
                    <span className="font-bold">No questions available in this filter!</span>
                    <p className="text-amber-300/80">
                      {poolFilter === 'UNATTEMPTED_ONLY'
                        ? 'You have attempted all available questions matching these topics and source filters! Switch to "Entire Question Bank" to review, or reset your question history.'
                        : poolFilter === 'INCORRECT_ONLY'
                        ? 'You currently have 0 recorded incorrect questions in this selection. Great job! Switch to "Fresh Questions Only" or "Entire Question Bank".'
                        : 'No questions match the current combination of topic and difficulty filters. Please broaden your selection.'}
                    </p>
                  </div>
                </div>
              )}
            </div>

            {/* Card 3: Question Count Selector */}
            <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-5 sm:p-6 space-y-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <Target className="w-5 h-5 text-amber-400" />
                  <h3 className="text-base font-bold text-white">
                    3. Number of Questions (<span className="text-amber-400 font-mono">{questionCount}</span>)
                  </h3>
                </div>
                <span className="text-xs text-slate-400">
                  Select any preset or type an exact number
                </span>
              </div>

              {/* Preset Chips */}
              <div className="flex flex-wrap items-center gap-2">
                {[5, 10, 15, 20, 25, 30, 50, 90, 100, 180].map(n => {
                  const isSelected = questionCount === n && customCountInput === n.toString();
                  return (
                    <button
                      key={n}
                      onClick={() => handleSelectCountPreset(n)}
                      className={`px-3.5 py-2 rounded-lg text-xs font-bold font-mono transition-all cursor-pointer ${
                        isSelected
                          ? 'bg-amber-500 text-slate-950 shadow-md ring-2 ring-amber-400'
                          : 'bg-slate-800/90 text-slate-300 hover:bg-slate-750 hover:text-white border border-slate-700/80'
                      }`}
                    >
                      {n} Qs
                    </button>
                  );
                })}
              </div>

              {/* Custom Number Input */}
              <div className="pt-2 flex items-center space-x-3">
                <label className="text-xs text-slate-400 font-medium whitespace-nowrap">
                  Or enter custom $N$:
                </label>
                <div className="relative max-w-xs">
                  <input
                    type="number"
                    min="1"
                    max={matchingPoolCount}
                    value={customCountInput}
                    onChange={e => handleCustomCountChange(e.target.value)}
                    placeholder="e.g. 35"
                    className="w-36 rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-sm font-bold font-mono text-white focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500"
                  />
                  <span className="ml-2 text-xs text-slate-500 font-mono">
                    max {matchingPoolCount.toLocaleString()}
                  </span>
                </div>
              </div>
            </div>

            {/* Card 4: Topic Selection */}
            <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-5 sm:p-6 space-y-4">
              <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                <div className="flex items-center space-x-2">
                  <Layers className="w-5 h-5 text-blue-400" />
                  <h3 className="text-base font-bold text-white">
                    4. CFA Topics Filter
                  </h3>
                  <span className="text-xs text-slate-400 font-mono">
                    ({selectedTopics.length === 0 ? 'All 10 Topics' : `${selectedTopics.length} Selected`})
                  </span>
                </div>
                <div className="flex items-center space-x-2">
                  <button
                    onClick={handleSelectAllTopics}
                    className={`px-2.5 py-1 text-xs font-semibold rounded transition-colors cursor-pointer ${
                      selectedTopics.length === 0
                        ? 'bg-blue-600 text-white'
                        : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
                    }`}
                  >
                    All 10 Topics
                  </button>
                  {selectedTopics.length > 0 && (
                    <button
                      onClick={handleClearAllTopics}
                      className="px-2.5 py-1 text-xs font-semibold rounded bg-slate-800 text-slate-400 hover:text-white transition-colors cursor-pointer"
                    >
                      Clear Selection
                    </button>
                  )}
                </div>
              </div>

              {/* Topics Pills Grid */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-1">
                {ALL_TOPICS.map(topic => {
                  const isChecked = selectedTopics.includes(topic);
                  const countInBank = masterQuestions.filter(q => q.topic === topic).length;
                  return (
                    <button
                      key={topic}
                      onClick={() => handleToggleTopic(topic)}
                      className={`flex items-center justify-between p-2.5 rounded-lg border text-left text-xs font-medium transition-all cursor-pointer ${
                        isChecked
                          ? 'border-blue-500 bg-blue-950/40 text-blue-200 ring-1 ring-blue-500'
                          : selectedTopics.length === 0
                          ? 'border-slate-800 bg-slate-900/60 text-slate-300 hover:border-slate-700 hover:bg-slate-850'
                          : 'border-slate-850 bg-slate-950/40 text-slate-500 hover:border-slate-800'
                      }`}
                    >
                      <div className="flex items-center space-x-2 truncate pr-2">
                        <div className={`w-3.5 h-3.5 rounded flex items-center justify-center shrink-0 ${
                          isChecked ? 'bg-blue-500 text-white' : 'border border-slate-700 bg-slate-800'
                        }`}>
                          {isChecked && <Check className="w-2.5 h-2.5 stroke-[3]" />}
                        </div>
                        <span className="truncate">{topic}</span>
                      </div>
                      <span className="text-[10px] font-mono text-slate-500 shrink-0">
                        {countInBank} Qs
                      </span>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Card 5: Difficulty & Source & Learning Settings */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              {/* Difficulty Filter */}
              <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-5 space-y-3">
                <div className="flex items-center space-x-2">
                  <Sliders className="w-4 h-4 text-purple-400" />
                  <h3 className="text-sm font-bold text-white">Difficulty Level</h3>
                </div>
                <div className="grid grid-cols-2 gap-2">
                  {(['Mixed', 'Easy', 'Medium', 'Hard'] as const).map(diff => (
                    <button
                      key={diff}
                      onClick={() => setSelectedDifficulty(diff)}
                      className={`px-3 py-2 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                        selectedDifficulty === diff
                          ? 'bg-purple-600 text-white shadow-xs'
                          : 'bg-slate-850 text-slate-300 hover:bg-slate-800 border border-slate-800'
                      }`}
                    >
                      {diff}
                    </button>
                  ))}
                </div>
              </div>

              {/* Question Sources */}
              <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-5 space-y-3">
                <div className="flex items-center space-x-2">
                  <BookOpen className="w-4 h-4 text-emerald-400" />
                  <h3 className="text-sm font-bold text-white">Question Sources</h3>
                </div>
                <div className="grid grid-cols-3 gap-1.5">
                  <button
                    onClick={() => setSourceFilter('ALL')}
                    className={`px-2 py-2 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                      sourceFilter === 'ALL'
                        ? 'bg-emerald-600 text-white shadow-xs'
                        : 'bg-slate-850 text-slate-400 hover:text-white border border-slate-800'
                    }`}
                  >
                    All Sources
                  </button>
                  <button
                    onClick={() => setSourceFilter('MOCKS_ONLY')}
                    className={`px-2 py-2 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                      sourceFilter === 'MOCKS_ONLY'
                        ? 'bg-emerald-600 text-white shadow-xs'
                        : 'bg-slate-850 text-slate-400 hover:text-white border border-slate-800'
                    }`}
                  >
                    10 Mocks (1,800)
                  </button>
                  <button
                    onClick={() => setSourceFilter('CURRICULUM_ONLY')}
                    className={`px-2 py-2 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                      sourceFilter === 'CURRICULUM_ONLY'
                        ? 'bg-emerald-600 text-white shadow-xs'
                        : 'bg-slate-850 text-slate-400 hover:text-white border border-slate-800'
                    }`}
                  >
                    Curriculum (1,010)
                  </button>
                </div>
              </div>

              {/* Auto-Advance Setting */}
              <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-5 space-y-3 md:col-span-2">
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-2">
                    <Clock className="w-4 h-4 text-amber-400" />
                    <div>
                      <h3 className="text-sm font-bold text-white">
                        Auto-Advance to Next Question After Answer
                      </h3>
                      <p className="text-xs text-slate-400">
                        You can always read at your own pace and click "Next" manually, or set an automatic countdown.
                      </p>
                    </div>
                  </div>
                </div>

                <div className="flex flex-wrap items-center gap-2 pt-1">
                  {[
                    { label: 'Manual (Read at your pace)', value: 0 },
                    { label: 'Fast (3 seconds)', value: 3 },
                    { label: 'Standard (5 seconds)', value: 5 },
                    { label: 'Relaxed (8 seconds)', value: 8 }
                  ].map(item => (
                    <button
                      key={item.value}
                      onClick={() => setAutoAdvanceDelay(item.value)}
                      className={`px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all cursor-pointer ${
                        autoAdvanceDelay === item.value
                          ? 'bg-amber-500 text-slate-950 font-bold shadow-xs'
                          : 'bg-slate-850 text-slate-300 hover:bg-slate-800 border border-slate-800'
                      }`}
                    >
                      {item.label}
                    </button>
                  ))}
                </div>
              </div>

              {/* Shuffle Choices Toggle */}
              <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-4 md:col-span-2 flex items-center justify-between">
                <div>
                  <h4 className="text-xs font-bold text-white">Randomize Answer Choices</h4>
                  <p className="text-[11px] text-slate-400">Randomly shuffle A, B, C positions for each question while preserving answer key alignment.</p>
                </div>
                <button
                  type="button"
                  onClick={() => setRandomizeChoices(!randomizeChoices)}
                  className={`relative inline-flex h-6 w-11 shrink-0 cursor-pointer rounded-full border-2 border-transparent transition-colors duration-200 ease-in-out focus:outline-none ${
                    randomizeChoices ? 'bg-amber-500' : 'bg-slate-750'
                  }`}
                >
                  <span
                    className={`pointer-events-none inline-block h-5 w-5 transform rounded-full bg-white shadow-lg ring-0 transition duration-200 ease-in-out ${
                      randomizeChoices ? 'translate-x-5' : 'translate-x-0'
                    }`}
                  />
                </button>
              </div>
            </div>
          </div>

          {/* Launch Bottom Bar */}
          <div className="flex items-center justify-between pt-4 border-t border-slate-800">
            <button
              onClick={onBackToHome}
              className="text-xs text-slate-400 hover:text-white transition-colors cursor-pointer"
            >
              ← Cancel & Return to Dashboard
            </button>

            <button
              onClick={() => handleStartQuiz()}
              className="inline-flex items-center space-x-2 rounded-xl bg-gradient-to-r from-amber-500 to-orange-600 px-8 py-3.5 text-sm font-black text-white shadow-xl hover:from-amber-400 hover:to-orange-500 hover:scale-[1.02] active:scale-[0.98] transition-all cursor-pointer"
            >
              <Zap className="w-4 h-4 fill-white" />
              <span>Start Quiz ({questionCount} Questions)</span>
              <ArrowRight className="w-4 h-4" />
            </button>
          </div>
        </main>
      </div>
    );
  }

  // ----------------------------------------------------------------------------------
  // RENDER: LINEAR QUESTION REVISION WALKTHROUGH
  // ----------------------------------------------------------------------------------
  if (phase === 'REVISION') {
    if (attemptedQuestionsList.length === 0) {
      return (
        <div className="min-h-screen bg-slate-900 text-slate-100 flex flex-col font-sans">
          <header className="border-b border-slate-800 bg-slate-950 px-6 py-4 sticky top-0 z-30 shadow-md">
            <div className="mx-auto flex max-w-6xl items-center justify-between">
              <button
                type="button"
                onClick={() => setPhase('CONFIG')}
                className="flex items-center space-x-1.5 rounded-lg border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-semibold text-slate-200 hover:bg-slate-750 hover:text-white transition-colors cursor-pointer"
              >
                <ArrowLeft className="w-4 h-4" />
                <span>Exit Revision</span>
              </button>
              <div className="flex items-center space-x-2">
                <BookOpen className="w-5 h-5 text-blue-400" />
                <h1 className="text-base font-bold text-white">
                  Linear Question Revision Walkthrough
                </h1>
              </div>
              <button
                type="button"
                onClick={onBackToHome}
                className="text-xs text-slate-400 hover:text-white transition-colors cursor-pointer"
              >
                Dashboard
              </button>
            </div>
          </header>

          <main className="flex-1 flex items-center justify-center p-6">
            <div className="max-w-md w-full rounded-2xl border border-slate-800 bg-slate-950/80 p-8 text-center space-y-4 shadow-xl">
              <div className="w-12 h-12 rounded-full bg-blue-950 border border-blue-800 flex items-center justify-center mx-auto text-blue-400">
                <BookOpen className="w-6 h-6" />
              </div>
              <h3 className="text-lg font-bold text-white">No Attempted Questions in This Filter</h3>
              <p className="text-xs text-slate-300 leading-relaxed">
                {revisionFilter !== 'ALL' || revisionTopic !== 'ALL'
                  ? 'No questions match your currently active filter. Try switching to "All Attempted" or reset filters.'
                  : 'You have not attempted any questions yet. Start a Mock Exam or generate a Rapid Practice Quiz to begin building your revision bank!'}
              </p>
              <div className="flex flex-col sm:flex-row gap-2 pt-2 justify-center">
                {revisionFilter !== 'ALL' && (
                  <button
                    type="button"
                    onClick={() => {
                      setRevisionFilter('ALL');
                      setRevisionTopic('ALL');
                      setRevisionSearch('');
                    }}
                    className="px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-bold text-xs transition-colors cursor-pointer"
                  >
                    View All Attempted Questions ({bankStats.totalAttempted})
                  </button>
                )}
                <button
                  type="button"
                  onClick={() => setPhase('CONFIG')}
                  className="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-750 text-slate-200 font-bold text-xs border border-slate-700 transition-colors cursor-pointer"
                >
                  Return to Quiz Config
                </button>
              </div>
            </div>
          </main>
        </div>
      );
    }

    const currentRevQ = attemptedQuestionsList[revisionIndex] || attemptedQuestionsList[0];
    const currentRevHistory = questionHistory[currentRevQ.id];
    const currentRevGlobalIdx = masterQuestions.findIndex(q => q.id === currentRevQ.id);
    const isRevFlagged = !!flaggedQuestions[currentRevQ.id];
    const retestChoice = retestAnswers[currentRevQ.id];

    const revChoices: { key: ChoiceKey; text: string }[] = [
      { key: 'A', text: currentRevQ.choices.A },
      { key: 'B', text: currentRevQ.choices.B },
      { key: 'C', text: currentRevQ.choices.C }
    ];

    return (
      <div className="min-h-screen bg-slate-900 text-slate-100 flex flex-col font-sans">
        {/* Top Revision Bar */}
        <header className="border-b border-slate-800 bg-slate-950 px-4 py-3 sticky top-0 z-40 shadow-md">
          <div className="mx-auto flex max-w-6xl items-center justify-between gap-4">
            {/* Left: Exit & Index */}
            <div className="flex items-center space-x-3">
              <button
                type="button"
                onClick={() => setPhase('CONFIG')}
                className="flex items-center space-x-1 rounded-lg border border-slate-700 bg-slate-800/80 px-2.5 py-1.5 text-xs font-semibold text-slate-300 hover:bg-slate-750 hover:text-white transition-colors cursor-pointer"
                title="Return to Config"
              >
                <ArrowLeft className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Exit Revision</span>
              </button>

              <div className="flex items-baseline space-x-1.5">
                <span className="text-base font-black font-mono text-white">
                  Revision Q {revisionIndex + 1}
                </span>
                <span className="text-xs text-slate-500 font-mono">
                  of {attemptedQuestionsList.length}
                </span>
              </div>
            </div>

            {/* Middle: Progress Bar & Global ID */}
            <div className="hidden md:flex flex-1 max-w-md flex-col space-y-1">
              <div className="flex justify-between text-[11px] text-slate-400 font-mono">
                <span className="truncate">Bank #{currentRevGlobalIdx + 1} of 2,810 • {currentRevQ.id}</span>
                <span>{Math.round(((revisionIndex + 1) / attemptedQuestionsList.length) * 100)}%</span>
              </div>
              <div className="w-full h-1.5 rounded-full bg-slate-800 overflow-hidden">
                <div
                  className="h-full bg-gradient-to-r from-blue-500 to-indigo-500 transition-all duration-200"
                  style={{ width: `${((revisionIndex + 1) / attemptedQuestionsList.length) * 100}%` }}
                />
              </div>
            </div>

            {/* Right: Tools & Grid */}
            <div className="flex items-center space-x-2 sm:space-x-3">
              <button
                type="button"
                onClick={() => setIsCalculatorOpen(true)}
                className="flex items-center space-x-1 rounded bg-blue-700 hover:bg-blue-600 px-2.5 py-1 text-xs font-semibold text-white shadow-xs transition-colors cursor-pointer"
                title="Open Financial Calculator"
              >
                <Calculator className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Calculator</span>
              </button>

              <button
                type="button"
                onClick={() => setIsRevisionNavigatorOpen(!isRevisionNavigatorOpen)}
                className="flex items-center space-x-1 rounded bg-slate-800 hover:bg-slate-750 px-2.5 py-1 text-xs font-semibold text-slate-300 border border-slate-700 transition-colors cursor-pointer"
                title="View Revision Question Grid"
              >
                <ListOrdered className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Grid ({attemptedQuestionsList.length})</span>
              </button>
            </div>
          </div>
        </header>

        {/* Linear Revision Filter & Search Strip */}
        <div className="bg-slate-950/80 border-b border-slate-850 px-4 py-2.5 backdrop-blur-xs sticky top-[57px] z-30">
          <div className="mx-auto max-w-6xl flex flex-wrap items-center justify-between gap-3 text-xs">
            {/* Filter Pills */}
            <div className="flex flex-wrap items-center gap-1.5 font-semibold">
              <span className="text-slate-500 font-mono text-[11px] mr-1 hidden sm:inline">Filter:</span>
              <button
                type="button"
                onClick={() => { setRevisionFilter('ALL'); setRevisionIndex(0); }}
                className={`px-2.5 py-1 rounded-md transition-colors cursor-pointer ${
                  revisionFilter === 'ALL'
                    ? 'bg-blue-600 text-white font-bold'
                    : 'bg-slate-850 text-slate-400 hover:text-white'
                }`}
              >
                All ({masterQuestions.filter(q => !!questionHistory[q.id]).length})
              </button>
              <button
                type="button"
                onClick={() => { setRevisionFilter('MOCKS'); setRevisionIndex(0); }}
                className={`px-2.5 py-1 rounded-md transition-colors cursor-pointer ${
                  revisionFilter === 'MOCKS'
                    ? 'bg-blue-600 text-white font-bold'
                    : 'bg-slate-850 text-slate-400 hover:text-white'
                }`}
              >
                From Mocks ({bankStats.mockStats.attempted})
              </button>
              <button
                type="button"
                onClick={() => { setRevisionFilter('QUIZ'); setRevisionIndex(0); }}
                className={`px-2.5 py-1 rounded-md transition-colors cursor-pointer ${
                  revisionFilter === 'QUIZ'
                    ? 'bg-emerald-600 text-white font-bold'
                    : 'bg-slate-850 text-slate-400 hover:text-white'
                }`}
              >
                From Practice Quiz ({bankStats.quizStats.attempted})
              </button>
              <button
                type="button"
                onClick={() => { setRevisionFilter('INCORRECT'); setRevisionIndex(0); }}
                className={`px-2.5 py-1 rounded-md transition-colors cursor-pointer ${
                  revisionFilter === 'INCORRECT'
                    ? 'bg-rose-900/80 text-rose-200 font-bold'
                    : 'bg-slate-850 text-slate-400 hover:text-white'
                }`}
              >
                Incorrect ({bankStats.totalIncorrect})
              </button>
              <button
                type="button"
                onClick={() => { setRevisionFilter('FLAGGED'); setRevisionIndex(0); }}
                className={`px-2.5 py-1 rounded-md transition-colors cursor-pointer ${
                  revisionFilter === 'FLAGGED'
                    ? 'bg-amber-900/80 text-amber-200 font-bold'
                    : 'bg-slate-850 text-slate-400 hover:text-white'
                }`}
              >
                Flagged ({Object.values(flaggedQuestions).filter(Boolean).length})
              </button>
            </div>

            {/* Topic & Sort & Search */}
            <div className="flex items-center space-x-2 shrink-0">
              <select
                value={revisionSort}
                onChange={e => { setRevisionSort(e.target.value as any); setRevisionIndex(0); }}
                aria-label="Sort order for linear revision"
                className="rounded-lg border border-slate-700 bg-slate-900 px-2 py-1 text-xs font-semibold text-slate-300 focus:outline-none focus:border-blue-500 max-w-[170px] truncate"
              >
                <option value="CANONICAL">Canonical Sequence (1 → 2,810)</option>
                <option value="INCORRECT_FIRST">Incorrect First</option>
                <option value="TOPIC">Topic Alphabetical</option>
              </select>

              <select
                value={revisionTopic}
                onChange={e => { setRevisionTopic(e.target.value as any); setRevisionIndex(0); }}
                aria-label="Filter revision by CFA topic"
                className="rounded-lg border border-slate-700 bg-slate-900 px-2 py-1 text-xs font-semibold text-slate-300 focus:outline-none focus:border-blue-500 max-w-[150px] sm:max-w-[180px] truncate"
              >
                <option value="ALL">All 10 Topics</option>
                {ALL_TOPICS.map(t => (
                  <option key={t} value={t}>{t}</option>
                ))}
              </select>

              <div className="relative">
                <input
                  type="text"
                  placeholder="Search stem or ID..."
                  value={revisionSearch}
                  onChange={e => { setRevisionSearch(e.target.value); setRevisionIndex(0); }}
                  aria-label="Search questions by stem or ID"
                  className="rounded-lg border border-slate-700 bg-slate-900 pl-7 pr-2 py-1 text-xs text-white placeholder-slate-500 focus:outline-none focus:border-blue-500 w-36 sm:w-44"
                />
                <Search className="w-3.5 h-3.5 text-slate-500 absolute left-2 top-2 pointer-events-none" />
              </div>
            </div>
          </div>
        </div>

        {/* Main Content Area */}
        <div className="flex flex-1 overflow-hidden relative">
          <main
            ref={questionContainerRef}
            className="flex-1 overflow-y-auto px-4 py-6 md:px-8 max-w-4xl mx-auto w-full pb-28"
          >
            {/* Metadata Bar */}
            <div className="mb-4 flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
              <div className="flex flex-wrap items-center gap-2">
                <span className="rounded bg-blue-950 text-blue-300 px-2.5 py-0.5 text-xs font-bold border border-blue-800">
                  {currentRevQ.topic}
                </span>
                <span className="text-xs text-slate-400 font-mono">
                  {currentRevQ.id}
                </span>

                {/* Source Badges */}
                {currentRevHistory?.attemptedInMock && (
                  <span className="rounded-full bg-blue-900/60 text-blue-300 border border-blue-700 px-2 py-0.2 text-[11px] font-bold">
                    Mock Exam: {currentRevHistory.mockOutcome === 'CORRECT' ? '✓ Correct' : '✗ Incorrect'}
                  </span>
                )}
                {currentRevHistory?.attemptedInPracticeQuiz && (
                  <span className="rounded-full bg-emerald-900/60 text-emerald-300 border border-emerald-700 px-2 py-0.2 text-[11px] font-bold">
                    Practice Quiz: {currentRevHistory.quizOutcome === 'CORRECT' ? '✓ Correct' : '✗ Incorrect'}
                  </span>
                )}
              </div>

              <div className="flex items-center space-x-2">
                <span
                  className={`rounded px-2 py-0.5 text-[11px] font-bold ${
                    currentRevQ.difficulty === 'Easy'
                      ? 'bg-emerald-950 text-emerald-400 border border-emerald-800'
                      : currentRevQ.difficulty === 'Hard'
                      ? 'bg-purple-950 text-purple-400 border border-purple-800'
                      : 'bg-blue-950 text-blue-400 border border-blue-800'
                  }`}
                >
                  {currentRevQ.difficulty}
                </span>

                {/* Bookmark Toggle */}
                <button
                  type="button"
                  onClick={handleToggleRevisionFlag}
                  className={`flex items-center space-x-1 rounded px-2 py-0.5 text-xs font-semibold border transition-colors cursor-pointer ${
                    isRevFlagged
                      ? 'bg-amber-950 text-amber-300 border-amber-700'
                      : 'bg-slate-800 text-slate-400 border-slate-700 hover:text-white'
                  }`}
                  title="Bookmark question for review"
                >
                  <Bookmark className={`w-3.5 h-3.5 ${isRevFlagged ? 'fill-amber-400 text-amber-400' : ''}`} />
                  <span className="hidden sm:inline">{isRevFlagged ? 'Flagged' : 'Flag'}</span>
                </button>
              </div>
            </div>

            {/* Question Stem */}
            <div className="mb-6 space-y-4">
              {currentRevQ.tableData && currentRevQ.questionText.includes('[TABLE]') ? (
                (() => {
                  const parts = currentRevQ.questionText.split('[TABLE]');
                  const beforeTable = parts[0]?.trim();
                  const afterTable = parts.slice(1).join('[TABLE]').trim();
                  return (
                    <div className="space-y-4">
                      {beforeTable && (
                        <div className="text-base sm:text-lg font-normal text-slate-100 leading-relaxed">
                          <FormattedText text={beforeTable} />
                        </div>
                      )}
                      <div className="my-4 bg-slate-950 p-3 rounded-xl border border-slate-800 overflow-x-auto">
                        <DataTable tableData={currentRevQ.tableData} />
                      </div>
                      {afterTable && (
                        <div className="text-base sm:text-lg font-normal text-slate-100 leading-relaxed">
                          <FormattedText text={afterTable} />
                        </div>
                      )}
                    </div>
                  );
                })()
              ) : (
                <>
                  <div className="text-base sm:text-lg font-normal text-slate-100 leading-relaxed">
                    <FormattedText text={currentRevQ.questionText} />
                  </div>
                  {currentRevQ.tableData && (
                    <div className="my-4 bg-slate-950 p-3 rounded-xl border border-slate-800 overflow-x-auto">
                      <DataTable tableData={currentRevQ.tableData} />
                    </div>
                  )}
                </>
              )}

              {currentRevQ.chartData && (
                <div className="my-4 bg-slate-950 p-3 rounded-xl border border-slate-800">
                  <FinancialChart chartData={currentRevQ.chartData} />
                </div>
              )}
            </div>

            {/* Options Review and Interactive Re-test */}
            <div className="space-y-3" role="radiogroup" aria-label="Choices">
              <div className="text-xs text-slate-400 font-semibold flex items-center justify-between pb-1">
                <span>Options & Answer Review (Click any option to test yourself again):</span>
                {retestChoice && (
                  <span className="font-mono text-emerald-400">
                    Re-tested: {retestChoice === currentRevQ.correctAnswer ? '✓ Correct!' : `✗ Selected ${retestChoice}`}
                  </span>
                )}
              </div>

              {revChoices.map(choice => {
                const isCorrect = choice.key === currentRevQ.correctAnswer;
                const wasUserAnswer = currentRevHistory?.lastAnswer === choice.key;
                const isRetestedChoice = retestChoice === choice.key;

                return (
                  <div
                    key={choice.key}
                    onClick={() => handleRetestOption(choice.key)}
                    className={`flex items-start space-x-3.5 rounded-xl border p-4 transition-all duration-150 cursor-pointer ${
                      isCorrect
                        ? 'border-emerald-500 bg-emerald-950/40 text-emerald-100 ring-2 ring-emerald-500/70 shadow-md'
                        : isRetestedChoice && !isCorrect
                        ? 'border-rose-500 bg-rose-950/50 text-rose-100 ring-2 ring-rose-500/70 shadow-md'
                        : wasUserAnswer && !isCorrect
                        ? 'border-rose-900/80 bg-rose-950/30 text-rose-200'
                        : 'border-slate-800 bg-slate-950/60 hover:bg-slate-850 hover:border-slate-700 text-slate-300'
                    }`}
                  >
                    {/* Letter Badge */}
                    <div className="pt-0.5">
                      <div
                        className={`flex h-6 w-6 items-center justify-center rounded-full text-xs font-bold font-mono ${
                          isCorrect
                            ? 'bg-emerald-500 text-slate-950'
                            : isRetestedChoice && !isCorrect
                            ? 'bg-rose-500 text-white'
                            : wasUserAnswer && !isCorrect
                            ? 'bg-rose-900 text-rose-200 border border-rose-700'
                            : 'border border-slate-700 bg-slate-900 text-slate-400'
                        }`}
                      >
                        {choice.key}
                      </div>
                    </div>

                    {/* Text */}
                    <div className="flex-1 text-sm sm:text-base font-medium leading-relaxed">
                      <FormattedText text={choice.text} />
                    </div>

                    {/* Status Badges */}
                    <div className="shrink-0 flex flex-col items-end gap-1 pt-0.5">
                      {isCorrect && (
                        <span className="inline-flex items-center space-x-1 rounded-full bg-emerald-900/80 text-emerald-300 border border-emerald-700 px-2 py-0.5 text-[11px] font-bold">
                          <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                          <span>Correct Answer</span>
                        </span>
                      )}
                      {wasUserAnswer && !isCorrect && (
                        <span className="inline-flex items-center space-x-1 rounded-full bg-rose-950/80 text-rose-300 border border-rose-800 px-2 py-0.5 text-[10px] font-bold">
                          <XCircle className="w-3 h-3 text-rose-400" />
                          <span>Your Previous Choice</span>
                        </span>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>

            {/* Official CFA Institute Solution */}
            <div className="mt-6 rounded-2xl border border-slate-700/80 bg-slate-950 p-5 sm:p-6 shadow-xl space-y-4">
              <div className="flex items-center justify-between pb-3 border-b border-slate-800">
                <div className="flex items-center space-x-2 text-xs font-bold uppercase tracking-wider text-slate-400">
                  <BookOpen className="w-4 h-4 text-amber-400" />
                  <span>Official CFA Institute Solution & Method</span>
                </div>
                <span className="text-xs font-mono text-emerald-400 font-bold">
                  Correct Answer: Option {currentRevQ.correctAnswer}
                </span>
              </div>

              <OptionExplanationReview question={currentRevQ} userAnswer={currentRevHistory?.lastAnswer} />
            </div>
          </main>

          {/* Revision Question Navigator Drawer */}
          {isRevisionNavigatorOpen && (
            <div className="absolute right-0 top-0 bottom-0 w-80 bg-slate-950 border-l border-slate-800 z-30 flex flex-col shadow-2xl p-4 animate-in slide-in-from-right duration-200">
              <div className="flex items-center justify-between pb-3 border-b border-slate-800">
                <h4 className="text-sm font-bold text-white flex items-center space-x-1.5">
                  <ListOrdered className="w-4 h-4 text-blue-400" />
                  <span>Revision Navigator</span>
                </h4>
                <button
                  type="button"
                  onClick={() => setIsRevisionNavigatorOpen(false)}
                  className="text-xs text-slate-400 hover:text-white cursor-pointer"
                >
                  ✕ Close
                </button>
              </div>

              {/* Legend */}
              <div className="py-2.5 flex items-center justify-between text-[11px] text-slate-400 border-b border-slate-850">
                <span className="flex items-center space-x-1">
                  <span className="w-2.5 h-2.5 rounded-full bg-emerald-500" />
                  <span>Correct</span>
                </span>
                <span className="flex items-center space-x-1">
                  <span className="w-2.5 h-2.5 rounded-full bg-rose-500" />
                  <span>Incorrect</span>
                </span>
                <span className="text-slate-500">
                  {attemptedQuestionsList.length} Total
                </span>
              </div>

              {/* Grid */}
              <div className="flex-1 overflow-y-auto py-3 grid grid-cols-5 gap-2 content-start font-mono">
                {attemptedQuestionsList.map((q, idx) => {
                  const rec = questionHistory[q.id];
                  const isCur = idx === revisionIndex;
                  const isCorr = rec?.lastOutcome === 'CORRECT';
                  const isFlag = !!flaggedQuestions[q.id];

                  return (
                    <button
                      key={q.id}
                      type="button"
                      onClick={() => handleJumpToRevision(idx)}
                      className={`relative flex items-center justify-center h-10 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                        isCur
                          ? 'ring-2 ring-blue-400 bg-blue-500 text-white'
                          : isCorr
                          ? 'bg-emerald-900/70 text-emerald-200 border border-emerald-700/80 hover:bg-emerald-800'
                          : 'bg-rose-900/70 text-rose-200 border border-rose-700/80 hover:bg-rose-800'
                      }`}
                    >
                      <span>{idx + 1}</span>
                      {isFlag && (
                        <span className="absolute top-1 right-1 w-1.5 h-1.5 rounded-full bg-amber-400" />
                      )}
                    </button>
                  );
                })}
              </div>
            </div>
          )}
        </div>

        {/* Bottom CBT Navigation Toolbar */}
        <footer className="border-t border-slate-800 bg-slate-950/95 backdrop-blur-md px-4 py-3 fixed bottom-0 left-0 right-0 z-20 shadow-lg">
          <div className="mx-auto flex max-w-4xl items-center justify-between gap-3">
            {/* Prev */}
            <button
              type="button"
              onClick={handlePrevRevision}
              disabled={revisionIndex === 0}
              className={`flex items-center space-x-1.5 rounded-xl px-4 py-2 text-xs font-bold transition-all cursor-pointer ${
                revisionIndex === 0
                  ? 'text-slate-600 bg-slate-900 cursor-not-allowed opacity-50'
                  : 'text-slate-300 bg-slate-800 hover:bg-slate-750 hover:text-white border border-slate-700'
              }`}
            >
              <ChevronLeft className="w-4 h-4" />
              <span>Previous</span>
            </button>

            {/* Jump Input & Index */}
            <div className="flex items-center space-x-2 text-xs text-slate-400 font-mono">
              <span className="hidden sm:inline">Go to:</span>
              <input
                type="number"
                min="1"
                max={attemptedQuestionsList.length}
                value={revisionJumpInput}
                onChange={e => {
                  setRevisionJumpInput(e.target.value);
                  const parsed = parseInt(e.target.value, 10);
                  if (!isNaN(parsed) && parsed >= 1 && parsed <= attemptedQuestionsList.length) {
                    setRevisionIndex(parsed - 1);
                  }
                }}
                className="w-14 rounded border border-slate-700 bg-slate-900 px-2 py-1 text-center font-bold text-white focus:outline-none focus:border-blue-500"
              />
              <span>/ {attemptedQuestionsList.length}</span>
            </div>

            {/* Next */}
            <button
              type="button"
              onClick={handleNextRevision}
              disabled={revisionIndex === attemptedQuestionsList.length - 1}
              className={`flex items-center space-x-2 rounded-xl px-6 py-2.5 text-xs font-black transition-all cursor-pointer shadow-md ${
                revisionIndex < attemptedQuestionsList.length - 1
                  ? 'bg-blue-600 hover:bg-blue-500 text-white'
                  : 'text-slate-600 bg-slate-900 cursor-not-allowed opacity-50'
              }`}
            >
              <span>Next</span>
              <ChevronRight className="w-4 h-4" />
            </button>
          </div>
        </footer>

        {/* Financial Calculator Modal */}
        <FinancialCalculator
          isOpen={isCalculatorOpen}
          onClose={() => setIsCalculatorOpen(false)}
        />
      </div>
    );
  }

  // ----------------------------------------------------------------------------------
  // RENDER: 2. ACTIVE PRACTICE & LEARN QUIZ
  // ----------------------------------------------------------------------------------
  if (phase === 'ACTIVE' && currentQ) {
    const selectedAnswer = userAnswers[currentQ.id];
    const hasAnswered = selectedAnswer !== undefined;
    const isCorrect = selectedAnswer === currentQ.correctAnswer;
    const isFlagged = !!flaggedQuestions[currentQ.id];

    const choices: { key: ChoiceKey; text: string }[] = [
      { key: 'A', text: currentQ.choices.A },
      { key: 'B', text: currentQ.choices.B },
      { key: 'C', text: currentQ.choices.C }
    ];

    return (
      <div className="min-h-screen bg-slate-900 text-slate-100 flex flex-col font-sans">
        {/* Top CBT Navigation Bar */}
        <header className="border-b border-slate-800 bg-slate-950 px-4 py-3 sticky top-0 z-40 shadow-md">
          <div className="mx-auto flex max-w-6xl items-center justify-between gap-4">
            {/* Left: Exit & Question Index */}
            <div className="flex items-center space-x-3">
              <button
                onClick={() => setShowExitModal(true)}
                className="flex items-center space-x-1 rounded-lg border border-slate-700 bg-slate-800/80 px-2.5 py-1.5 text-xs font-semibold text-slate-300 hover:bg-slate-750 hover:text-white transition-colors cursor-pointer"
                title="Exit quiz and view score"
              >
                <ArrowLeft className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Exit</span>
              </button>

              <div className="flex items-baseline space-x-1.5">
                <span className="text-base font-black font-mono text-white">
                  Q {currentIndex + 1}
                </span>
                <span className="text-xs text-slate-500 font-mono">
                  of {quizQuestions.length}
                </span>
              </div>

              {/* Streak Badge */}
              {streak > 1 && (
                <div className="hidden sm:inline-flex items-center space-x-1 rounded-full bg-orange-950/80 text-orange-400 border border-orange-800/70 px-2.5 py-0.5 text-xs font-bold animate-bounce">
                  <Flame className="w-3.5 h-3.5 fill-orange-500 text-orange-500" />
                  <span>{streak} in a row!</span>
                </div>
              )}
            </div>

            {/* Middle: Progress Bar */}
            <div className="hidden md:flex flex-1 max-w-xs flex-col space-y-1">
              <div className="flex justify-between text-[11px] text-slate-400 font-mono">
                <span>Progress</span>
                <span>{Math.round(((currentIndex + 1) / quizQuestions.length) * 100)}%</span>
              </div>
              <div className="w-full h-1.5 rounded-full bg-slate-800 overflow-hidden">
                <div
                  className="h-full bg-gradient-to-r from-amber-500 to-orange-500 transition-all duration-300"
                  style={{ width: `${((currentIndex + 1) / quizQuestions.length) * 100}%` }}
                />
              </div>
            </div>

            {/* Right: Live Score & Tools */}
            <div className="flex items-center space-x-2 sm:space-x-3">
              {/* Score Ticker */}
              <div className="flex items-center space-x-1.5 rounded-lg bg-slate-850 px-2.5 py-1 text-xs border border-slate-700/80">
                <Award className="w-3.5 h-3.5 text-amber-400" />
                <span className="font-mono text-slate-300">
                  <strong className="text-white">{scoreStats.correctCount}</strong>/{scoreStats.answeredCount}
                </span>
                {scoreStats.answeredCount > 0 && (
                  <span className={`text-[10px] font-bold px-1.5 py-0.2 rounded font-mono ${
                    scoreStats.accuracyPct >= 70 ? 'bg-emerald-900 text-emerald-300' : 'bg-amber-900 text-amber-300'
                  }`}>
                    {scoreStats.accuracyPct}%
                  </span>
                )}
              </div>

              {/* Timer */}
              <div className="flex items-center space-x-1 text-xs text-slate-400 font-mono hidden sm:flex">
                <Clock className="w-3.5 h-3.5 text-slate-500" />
                <span>{formatTime(totalQuizTimeSec)}</span>
              </div>

              {/* Calculator Trigger */}
              <button
                onClick={() => setIsCalculatorOpen(true)}
                className="flex items-center space-x-1 rounded bg-blue-700 hover:bg-blue-600 px-2.5 py-1 text-xs font-semibold text-white shadow-xs transition-colors cursor-pointer"
                title="Open Financial Calculator"
              >
                <Calculator className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Calculator</span>
              </button>

              {/* Question Grid / Navigator Drawer */}
              <button
                onClick={() => setIsNavigatorOpen(!isNavigatorOpen)}
                className="flex items-center space-x-1 rounded bg-slate-800 hover:bg-slate-750 px-2.5 py-1 text-xs font-semibold text-slate-300 border border-slate-700 transition-colors cursor-pointer"
                title="View Question Grid"
              >
                <Layers className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Grid</span>
              </button>
            </div>
          </div>
        </header>

        {/* Main Content Area */}
        <div className="flex flex-1 overflow-hidden relative">
          <main
            ref={questionContainerRef}
            className="flex-1 overflow-y-auto px-4 py-6 md:px-8 max-w-4xl mx-auto w-full pb-28"
          >
            {/* Question Header Metadata */}
            <div className="mb-4 flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
              <div className="flex items-center space-x-2">
                <span className="rounded bg-blue-950 text-blue-300 px-2.5 py-0.5 text-xs font-bold border border-blue-800">
                  {currentQ.topic}
                </span>
                {currentQ.subtopic && (
                  <span className="text-xs text-slate-400 font-medium hidden sm:inline">
                    • {currentQ.subtopic}
                  </span>
                )}
              </div>

              <div className="flex items-center space-x-2">
                <span
                  className={`rounded px-2 py-0.5 text-[11px] font-bold ${
                    currentQ.difficulty === 'Easy'
                      ? 'bg-emerald-950 text-emerald-400 border border-emerald-800'
                      : currentQ.difficulty === 'Hard'
                      ? 'bg-purple-950 text-purple-400 border border-purple-800'
                      : 'bg-blue-950 text-blue-400 border border-blue-800'
                  }`}
                >
                  {currentQ.difficulty}
                </span>

                {/* Bookmark Toggle */}
                <button
                  onClick={handleToggleFlag}
                  className={`flex items-center space-x-1 rounded px-2 py-0.5 text-xs font-semibold border transition-colors cursor-pointer ${
                    isFlagged
                      ? 'bg-amber-950 text-amber-300 border-amber-700'
                      : 'bg-slate-800 text-slate-400 border-slate-700 hover:text-white'
                  }`}
                  title="Bookmark question for review"
                >
                  <Bookmark className={`w-3.5 h-3.5 ${isFlagged ? 'fill-amber-400 text-amber-400' : ''}`} />
                  <span className="hidden sm:inline">{isFlagged ? 'Flagged' : 'Flag'}</span>
                </button>
              </div>
            </div>

            {/* Question Stem Text */}
            <div className="mb-6 space-y-4">
              {currentQ.tableData && currentQ.questionText.includes('[TABLE]') ? (
                (() => {
                  const parts = currentQ.questionText.split('[TABLE]');
                  const beforeTable = parts[0]?.trim();
                  const afterTable = parts.slice(1).join('[TABLE]').trim();
                  return (
                    <div className="space-y-4">
                      {beforeTable && (
                        <div className="text-base sm:text-lg font-normal text-slate-100 leading-relaxed">
                          <FormattedText text={beforeTable} />
                        </div>
                      )}
                      <div className="my-4 bg-slate-950 p-3 rounded-xl border border-slate-800 overflow-x-auto">
                        <DataTable tableData={currentQ.tableData} />
                      </div>
                      {afterTable && (
                        <div className="text-base sm:text-lg font-normal text-slate-100 leading-relaxed">
                          <FormattedText text={afterTable} />
                        </div>
                      )}
                    </div>
                  );
                })()
              ) : (
                <>
                  <div className="text-base sm:text-lg font-normal text-slate-100 leading-relaxed">
                    <FormattedText text={currentQ.questionText} />
                  </div>
                  {currentQ.tableData && (
                    <div className="my-4 bg-slate-950 p-3 rounded-xl border border-slate-800 overflow-x-auto">
                      <DataTable tableData={currentQ.tableData} />
                    </div>
                  )}
                </>
              )}

              {currentQ.chartData && (
                <div className="my-4 bg-slate-950 p-3 rounded-xl border border-slate-800">
                  <FinancialChart chartData={currentQ.chartData} />
                </div>
              )}
            </div>

            {/* Choice Options (A, B, C) */}
            <div className="space-y-3" role="radiogroup" aria-label="Choices">
              {choices.map(choice => {
                const isSelected = selectedAnswer === choice.key;
                const isCorrectChoice = choice.key === currentQ.correctAnswer;
                const showCorrect = hasAnswered && isCorrectChoice;
                const showIncorrect = hasAnswered && isSelected && !isCorrect;

                return (
                  <div
                    key={choice.key}
                    onClick={() => handleSelectOption(choice.key)}
                    className={`flex items-start space-x-3.5 rounded-xl border p-4 transition-all duration-150 ${
                      !hasAnswered
                        ? 'cursor-pointer border-slate-800 bg-slate-950/80 hover:border-slate-600 hover:bg-slate-850 text-slate-200'
                        : showCorrect
                        ? 'border-emerald-500 bg-emerald-950/50 text-emerald-100 ring-2 ring-emerald-500/70 shadow-lg'
                        : showIncorrect
                        ? 'border-red-500 bg-red-950/50 text-red-100 ring-2 ring-red-500/70 shadow-lg'
                        : 'border-slate-850 bg-slate-950/40 text-slate-400 opacity-60'
                    }`}
                  >
                    {/* Choice Key Letter Badge */}
                    <div className="pt-0.5">
                      <div
                        className={`flex h-6 w-6 items-center justify-center rounded-full text-xs font-bold font-mono transition-colors ${
                          showCorrect
                            ? 'bg-emerald-500 text-slate-950'
                            : showIncorrect
                            ? 'bg-red-500 text-white'
                            : isSelected
                            ? 'bg-blue-600 text-white'
                            : 'border border-slate-700 bg-slate-900 text-slate-300'
                        }`}
                      >
                        {choice.key}
                      </div>
                    </div>

                    {/* Choice Content Text */}
                    <div className="flex-1 text-sm sm:text-base font-medium leading-relaxed">
                      <FormattedText text={choice.text} />
                    </div>

                    {/* Reveal Status Badge */}
                    {hasAnswered && (
                      <div className="shrink-0 pt-0.5">
                        {showCorrect && (
                          <span className="inline-flex items-center space-x-1 rounded-full bg-emerald-900/80 text-emerald-300 border border-emerald-700 px-2 py-0.5 text-xs font-bold">
                            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                            <span>Correct</span>
                          </span>
                        )}
                        {showIncorrect && (
                          <span className="inline-flex items-center space-x-1 rounded-full bg-red-900/80 text-red-300 border border-red-700 px-2 py-0.5 text-xs font-bold">
                            <XCircle className="w-3.5 h-3.5 text-red-400" />
                            <span>Your Choice</span>
                          </span>
                        )}
                      </div>
                    )}
                  </div>
                );
              })}
            </div>

            {/* Instant Solution & Detailed Explanation Section */}
            {hasAnswered && (
              <div className="mt-6 rounded-2xl border border-slate-700/80 bg-slate-950 p-5 sm:p-6 shadow-xl space-y-4 animate-in fade-in slide-in-from-bottom-2 duration-200">
                {/* Result Headline Banner */}
                <div className={`flex flex-wrap items-center justify-between gap-2 pb-3 border-b border-slate-800 ${
                  isCorrect ? 'text-emerald-400' : 'text-amber-400'
                }`}>
                  <div className="flex items-center space-x-2">
                    {isCorrect ? (
                      <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                    ) : (
                      <XCircle className="w-5 h-5 text-red-400" />
                    )}
                    <span className="text-base font-black tracking-tight">
                      {isCorrect
                        ? 'Great job! Correct Answer!'
                        : `Incorrect. The correct answer is Option ${currentQ.correctAnswer}.`}
                    </span>
                  </div>

                  {/* Auto-Advance Countdown Pill */}
                  {countdown !== null && (
                    <div className="flex items-center space-x-2 text-xs">
                      <span className="font-mono text-amber-300 font-bold">
                        Advancing in {countdown}s...
                      </span>
                      <button
                        onClick={() => setIsCountdownPaused(!isCountdownPaused)}
                        className="underline text-slate-400 hover:text-white cursor-pointer"
                      >
                        {isCountdownPaused ? 'Resume timer' : 'Pause timer to read'}
                      </button>
                    </div>
                  )}
                </div>

                {/* Explanation Content */}
                <div className="space-y-2 text-slate-200">
                  <div className="flex items-center space-x-1.5 text-xs font-bold uppercase tracking-wider text-slate-400 mb-2">
                    <BookOpen className="w-4 h-4 text-amber-400" />
                    <span>Official CFA Institute Solution & Method</span>
                  </div>

                  <OptionExplanationReview question={currentQ} userAnswer={selectedAnswer} />
                </div>
              </div>
            )}
          </main>

          {/* Question Navigator Drawer */}
          {isNavigatorOpen && (
            <div className="absolute right-0 top-0 bottom-0 w-80 bg-slate-950 border-l border-slate-800 z-30 flex flex-col shadow-2xl p-4 animate-in slide-in-from-right duration-200">
              <div className="flex items-center justify-between pb-3 border-b border-slate-800">
                <h4 className="text-sm font-bold text-white flex items-center space-x-1.5">
                  <Layers className="w-4 h-4 text-amber-400" />
                  <span>Question Navigator</span>
                </h4>
                <button
                  onClick={() => setIsNavigatorOpen(false)}
                  className="text-xs text-slate-400 hover:text-white cursor-pointer"
                >
                  ✕ Close
                </button>
              </div>

              {/* Legend */}
              <div className="py-2.5 flex items-center justify-between text-[11px] text-slate-400 border-b border-slate-850">
                <span className="flex items-center space-x-1">
                  <span className="w-2.5 h-2.5 rounded-full bg-emerald-500" />
                  <span>Correct</span>
                </span>
                <span className="flex items-center space-x-1">
                  <span className="w-2.5 h-2.5 rounded-full bg-red-500" />
                  <span>Incorrect</span>
                </span>
                <span className="flex items-center space-x-1">
                  <span className="w-2.5 h-2.5 rounded-full bg-slate-700" />
                  <span>Unanswered</span>
                </span>
              </div>

              {/* Grid */}
              <div className="flex-1 overflow-y-auto py-3 grid grid-cols-5 gap-2 content-start">
                {quizQuestions.map((q, idx) => {
                  const ans = userAnswers[q.id];
                  const isCur = idx === currentIndex;
                  const isCorr = ans === q.correctAnswer;
                  const isFlag = !!flaggedQuestions[q.id];

                  return (
                    <button
                      key={q.id}
                      onClick={() => handleJumpToQuestion(idx)}
                      className={`relative flex items-center justify-center h-10 rounded-lg text-xs font-bold font-mono transition-all cursor-pointer ${
                        isCur
                          ? 'ring-2 ring-amber-400 bg-amber-500 text-slate-950'
                          : ans
                          ? isCorr
                            ? 'bg-emerald-900/80 text-emerald-200 border border-emerald-700'
                            : 'bg-red-900/80 text-red-200 border border-red-700'
                          : 'bg-slate-850 text-slate-400 border border-slate-800 hover:bg-slate-800 hover:text-white'
                      }`}
                    >
                      <span>{idx + 1}</span>
                      {isFlag && (
                        <span className="absolute top-1 right-1 w-1.5 h-1.5 rounded-full bg-amber-400" />
                      )}
                    </button>
                  );
                })}
              </div>

              {/* Finish Early button */}
              <button
                onClick={() => setPhase('RESULTS')}
                className="w-full mt-3 py-2 rounded-lg bg-slate-800 hover:bg-slate-750 text-xs font-bold text-slate-300 border border-slate-700 transition-colors cursor-pointer"
              >
                Finish Quiz & View Results
              </button>
            </div>
          )}
        </div>

        {/* Bottom CBT Navigation Toolbar */}
        <footer className="border-t border-slate-800 bg-slate-950/95 backdrop-blur-md px-4 py-3 fixed bottom-0 left-0 right-0 z-20 shadow-lg">
          <div className="mx-auto flex max-w-4xl items-center justify-between gap-3">
            {/* Prev Question */}
            <button
              onClick={handlePrev}
              disabled={currentIndex === 0}
              className={`flex items-center space-x-1.5 rounded-xl px-4 py-2 text-xs font-bold transition-all cursor-pointer ${
                currentIndex === 0
                  ? 'text-slate-600 bg-slate-900 cursor-not-allowed opacity-50'
                  : 'text-slate-300 bg-slate-800 hover:bg-slate-700 hover:text-white border border-slate-700'
              }`}
            >
              <ChevronLeft className="w-4 h-4" />
              <span>Previous</span>
            </button>

            {/* Answered Status / Quick Indicator */}
            <div className="text-xs text-slate-400 text-center font-mono">
              {!hasAnsweredCurrent ? (
                <span className="text-amber-400 animate-pulse">
                  Click an option above to reveal answer
                </span>
              ) : (
                <span className="text-emerald-400 font-bold">
                  Answer revealed • Study explanation
                </span>
              )}
            </div>

            {/* Next Question / Finish */}
            <button
              onClick={handleNext}
              className={`flex items-center space-x-2 rounded-xl px-6 py-2.5 text-xs font-black transition-all cursor-pointer shadow-md ${
                hasAnsweredCurrent
                  ? 'bg-gradient-to-r from-amber-500 to-orange-500 text-slate-950 hover:from-amber-400 hover:to-orange-400 hover:scale-[1.02] ring-2 ring-amber-400/50'
                  : 'bg-slate-800 text-slate-400 hover:bg-slate-750 hover:text-white border border-slate-700'
              }`}
            >
              <span>{currentIndex === quizQuestions.length - 1 ? 'Finish Quiz' : 'Next Question'}</span>
              <ChevronRight className="w-4 h-4" />
            </button>
          </div>
        </footer>

        {/* Financial Calculator Modal */}
        <FinancialCalculator
          isOpen={isCalculatorOpen}
          onClose={() => setIsCalculatorOpen(false)}
        />

        {/* Exit Confirmation Modal */}
        {showExitModal && (
          <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/80 backdrop-blur-sm p-4">
            <div className="w-full max-w-md rounded-2xl bg-slate-900 p-6 border border-slate-800 shadow-2xl space-y-4">
              <h3 className="text-lg font-bold text-white flex items-center space-x-2">
                <AlertCircle className="w-5 h-5 text-amber-400" />
                <span>Exit Practice Quiz?</span>
              </h3>
              <p className="text-sm text-slate-300 leading-relaxed">
                You have answered {scoreStats.answeredCount} of {quizQuestions.length} questions. Would you like to view your scorecard now or return directly to the main dashboard?
              </p>
              <div className="flex flex-col sm:flex-row gap-2 pt-2">
                <button
                  onClick={() => {
                    setShowExitModal(false);
                    setPhase('RESULTS');
                  }}
                  className="flex-1 py-2.5 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold text-xs transition-colors cursor-pointer"
                >
                  View Current Scorecard
                </button>
                <button
                  onClick={() => {
                    setShowExitModal(false);
                    onBackToHome();
                  }}
                  className="flex-1 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-750 text-slate-200 font-semibold text-xs border border-slate-700 transition-colors cursor-pointer"
                >
                  Return to Dashboard
                </button>
              </div>
              <button
                onClick={() => setShowExitModal(false)}
                className="w-full text-center text-xs text-slate-500 hover:text-slate-400 cursor-pointer pt-1"
              >
                Resume Quiz
              </button>
            </div>
          </div>
        )}
      </div>
    );
  }

  // ----------------------------------------------------------------------------------
  // RENDER: 3. RESULTS & PERFORMANCE REVIEW SCREEN
  // ----------------------------------------------------------------------------------
  const filteredReviewQuestions = quizQuestions.filter(q => {
    if (reviewFilter === 'INCORRECT') {
      return userAnswers[q.id] && userAnswers[q.id] !== q.correctAnswer;
    }
    if (reviewFilter === 'FLAGGED') {
      return !!flaggedQuestions[q.id];
    }
    return true;
  });

  const toggleExpandReview = (qId: string) => {
    setExpandedReviewIds(prev => ({
      ...prev,
      [qId]: !prev[qId]
    }));
  };

  const expandAllReview = () => {
    const all: Record<string, boolean> = {};
    quizQuestions.forEach(q => (all[q.id] = true));
    setExpandedReviewIds(all);
  };

  const collapseAllReview = () => {
    setExpandedReviewIds({});
  };

  return (
    <div className="min-h-screen bg-slate-900 text-slate-100 flex flex-col font-sans">
      {/* Header */}
      <header className="border-b border-slate-800 bg-slate-950/80 backdrop-blur-md px-6 py-4 sticky top-0 z-30 shadow-md">
        <div className="mx-auto flex max-w-5xl items-center justify-between">
          <div className="flex items-center space-x-2">
            <Trophy className="w-5 h-5 text-amber-400" />
            <h1 className="text-base sm:text-lg font-black text-white">
              Quiz Completed • Performance Report
            </h1>
          </div>
          <button
            onClick={onBackToHome}
            className="flex items-center space-x-1.5 rounded-lg border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-semibold text-slate-200 hover:bg-slate-700 hover:text-white transition-colors cursor-pointer"
          >
            <Home className="w-3.5 h-3.5" />
            <span>Portal Dashboard</span>
          </button>
        </div>
      </header>

      {/* Main Results Container */}
      <main className="mx-auto max-w-5xl px-4 py-8 sm:px-6 space-y-8 flex-1">
        {/* Hero Score Card */}
        <div className="relative overflow-hidden rounded-2xl border border-slate-800 bg-gradient-to-br from-slate-950 via-slate-900 to-amber-950/30 p-6 sm:p-8 shadow-2xl">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-6">
            <div className="space-y-3">
              <span className={`inline-flex items-center space-x-1.5 rounded-full px-3 py-1 text-xs font-bold border ${
                scoreStats.accuracyPct >= 70
                  ? 'bg-emerald-950 text-emerald-300 border-emerald-800'
                  : scoreStats.accuracyPct >= 60
                  ? 'bg-amber-950 text-amber-300 border-amber-800'
                  : 'bg-rose-950 text-rose-300 border-rose-800'
              }`}>
                {scoreStats.accuracyPct >= 70 ? (
                  <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                ) : (
                  <AlertCircle className="w-3.5 h-3.5 text-amber-400" />
                )}
                <span>
                  {scoreStats.accuracyPct >= 70
                    ? 'Above CFA Level I Passing Benchmark (MPS)'
                    : 'Targeted Review Recommended'}
                </span>
              </span>

              <div className="flex items-baseline space-x-4">
                <span className="text-5xl sm:text-6xl font-black font-mono text-white tracking-tight">
                  {scoreStats.correctCount}
                  <span className="text-3xl sm:text-4xl text-slate-500 font-normal">
                    /{scoreStats.total}
                  </span>
                </span>
                <span className={`text-3xl sm:text-4xl font-extrabold font-mono ${
                  scoreStats.accuracyPct >= 70 ? 'text-emerald-400' : 'text-amber-400'
                }`}>
                  {scoreStats.accuracyPct}%
                </span>
              </div>

              <p className="text-sm text-slate-300 max-w-lg leading-relaxed">
                You completed {scoreStats.answeredCount} questions in {formatTime(totalQuizTimeSec)} (average {scoreStats.answeredCount > 0 ? Math.round(totalQuizTimeSec / scoreStats.answeredCount) : 0}s per question).
                {bestStreak > 1 && ` Best streak: ${bestStreak} consecutive correct answers! 🔥`}
              </p>
            </div>

            {/* Action Buttons */}
            <div className="flex flex-col sm:flex-row md:flex-col gap-2.5 shrink-0">
              <button
                onClick={() => setPhase('CONFIG')}
                className="inline-flex items-center justify-center space-x-2 rounded-xl bg-gradient-to-r from-amber-500 to-orange-600 px-5 py-3 text-xs font-black text-white shadow-lg hover:from-amber-400 hover:to-orange-500 transition-all cursor-pointer"
              >
                <Zap className="w-4 h-4 fill-white" />
                <span>Start New Quiz</span>
              </button>

              <button
                onClick={handleRetakeQuiz}
                className="inline-flex items-center justify-center space-x-2 rounded-xl bg-slate-800 hover:bg-slate-750 px-5 py-2.5 text-xs font-bold text-slate-200 border border-slate-700 transition-colors cursor-pointer"
              >
                <RotateCcw className="w-3.5 h-3.5" />
                <span>Retake Same Questions</span>
              </button>

              {scoreStats.incorrectCount > 0 && (
                <button
                  onClick={handlePracticeIncorrectOnly}
                  className="inline-flex items-center justify-center space-x-2 rounded-xl bg-rose-950/80 hover:bg-rose-900 text-rose-300 border border-rose-800/80 px-5 py-2.5 text-xs font-bold transition-colors cursor-pointer"
                >
                  <RefreshCw className="w-3.5 h-3.5" />
                  <span>Practice Missed Qs Only ({scoreStats.incorrectCount})</span>
                </button>
              )}

              {bankStats.totalAttempted > 0 && (
                <button
                  type="button"
                  onClick={() => {
                    setRevisionFilter('ALL');
                    setRevisionIndex(0);
                    setPhase('REVISION');
                  }}
                  className="inline-flex items-center justify-center space-x-2 rounded-xl bg-blue-900/80 hover:bg-blue-800 text-blue-200 border border-blue-700/80 px-5 py-2.5 text-xs font-bold transition-colors cursor-pointer"
                >
                  <BookOpen className="w-3.5 h-3.5 text-blue-300" />
                  <span>Revise Attempted Linearly ({bankStats.totalAttempted} Qs)</span>
                </button>
              )}
            </div>
          </div>
        </div>

        {/* Question Bank Coverage Milestone Card */}
        <div className="rounded-2xl border border-slate-800 bg-slate-950/80 p-5 sm:p-6 shadow-xl space-y-4">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div className="flex items-center space-x-2.5">
              <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-emerald-500/20 text-emerald-400 border border-emerald-500/30">
                <BarChart3 className="w-4 h-4" />
              </div>
              <div>
                <h3 className="text-sm sm:text-base font-bold text-white flex items-center space-x-2">
                  <span>Question Bank Progress Updated</span>
                  <span className="text-xs font-mono font-bold text-emerald-400 bg-emerald-950/80 border border-emerald-800/80 rounded-full px-2 py-0.5">
                    +{scoreStats.answeredCount} Attempted
                  </span>
                </h3>
                <p className="text-xs text-slate-400">
                  Your answers have been permanently saved to your 2,810 question mastery record.
                </p>
              </div>
            </div>

            <span className="text-xs font-mono text-slate-400">
              <strong className="text-white">{bankStats.totalAttempted}</strong> of {bankStats.totalQuestions} questions explored ({Math.round((bankStats.totalAttempted / (bankStats.totalQuestions || 1)) * 100)}%)
            </span>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-1">
            <div className="rounded-xl bg-slate-900 border border-slate-850 p-3">
              <span className="text-[11px] text-slate-400">Bank Coverage</span>
              <div className="text-lg font-black font-mono text-white">
                {bankStats.totalAttempted} <span className="text-xs text-slate-500">/ {bankStats.totalQuestions}</span>
              </div>
            </div>
            <div className="rounded-xl bg-slate-900 border border-slate-850 p-3">
              <span className="text-[11px] text-emerald-400">Got Right Overall</span>
              <div className="text-lg font-black font-mono text-emerald-400">
                {bankStats.totalCorrect} <span className="text-xs text-emerald-500 font-normal">({bankStats.overallAccuracyPct}%)</span>
              </div>
            </div>
            <div className="rounded-xl bg-slate-900 border border-slate-850 p-3">
              <span className="text-[11px] text-rose-400">Got Wrong Overall</span>
              <div className="text-lg font-black font-mono text-rose-400">
                {bankStats.totalIncorrect}
              </div>
            </div>
            <div className="rounded-xl bg-slate-900 border border-slate-850 p-3">
              <span className="text-[11px] text-blue-400">Fresh (Unattempted)</span>
              <div className="text-lg font-black font-mono text-blue-400">
                {bankStats.totalUnattempted}
              </div>
            </div>
          </div>
        </div>

        {/* Topic & Difficulty Breakdown Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {/* Topic Performance Table */}
          <div className="md:col-span-2 rounded-xl border border-slate-800 bg-slate-950/60 p-5 space-y-4">
            <h3 className="text-sm font-bold text-white flex items-center space-x-2">
              <Layers className="w-4 h-4 text-blue-400" />
              <span>Topic Performance Breakdown</span>
            </h3>

            <div className="space-y-2">
              {topicStats.map(t => (
                <div key={t.topic} className="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-850 text-xs">
                  <div className="flex-1 truncate pr-3">
                    <span className="font-semibold text-slate-200 truncate">{t.topic}</span>
                  </div>
                  <div className="flex items-center space-x-4 shrink-0 font-mono">
                    <span className="text-slate-400">
                      {t.correct}/{t.total}
                    </span>
                    <span className={`w-12 text-right font-bold ${
                      t.accuracyPct >= 70 ? 'text-emerald-400' : 'text-amber-400'
                    }`}>
                      {t.accuracyPct}%
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Difficulty Breakdown */}
          <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-5 space-y-4">
            <h3 className="text-sm font-bold text-white flex items-center space-x-2">
              <Sliders className="w-4 h-4 text-purple-400" />
              <span>Difficulty Breakdown</span>
            </h3>

            <div className="space-y-3 pt-1">
              {(['Easy', 'Medium', 'Hard'] as const).map(diff => {
                const stat = difficultyStats[diff];
                const pct = stat.total > 0 ? Math.round((stat.correct / stat.total) * 100) : 0;
                return (
                  <div key={diff} className="space-y-1">
                    <div className="flex justify-between text-xs font-mono">
                      <span className="text-slate-300 font-semibold">{diff}</span>
                      <span className="text-slate-400">
                        {stat.correct}/{stat.total} ({pct}%)
                      </span>
                    </div>
                    <div className="w-full h-1.5 rounded-full bg-slate-800 overflow-hidden">
                      <div
                        className={`h-full ${
                          diff === 'Easy' ? 'bg-emerald-500' : diff === 'Hard' ? 'bg-purple-500' : 'bg-blue-500'
                        }`}
                        style={{ width: `${pct}%` }}
                      />
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>

        {/* Detailed Question Review Section */}
        <div className="space-y-4 pt-2">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-2 border-b border-slate-800">
            <div className="flex items-center space-x-2">
              <BookOpen className="w-5 h-5 text-amber-400" />
              <h3 className="text-base font-bold text-white">
                Detailed Solutions Review ({filteredReviewQuestions.length})
              </h3>
            </div>

            {/* Filter Pills */}
            <div className="flex items-center space-x-2">
              <div className="flex rounded-lg bg-slate-850 p-1 border border-slate-800 text-xs font-semibold">
                <button
                  onClick={() => setReviewFilter('ALL')}
                  className={`px-3 py-1 rounded-md transition-colors cursor-pointer ${
                    reviewFilter === 'ALL' ? 'bg-slate-700 text-white' : 'text-slate-400 hover:text-white'
                  }`}
                >
                  All ({quizQuestions.length})
                </button>
                <button
                  onClick={() => setReviewFilter('INCORRECT')}
                  className={`px-3 py-1 rounded-md transition-colors cursor-pointer ${
                    reviewFilter === 'INCORRECT' ? 'bg-red-900/80 text-red-200' : 'text-slate-400 hover:text-white'
                  }`}
                >
                  Incorrect ({scoreStats.incorrectCount})
                </button>
                <button
                  onClick={() => setReviewFilter('FLAGGED')}
                  className={`px-3 py-1 rounded-md transition-colors cursor-pointer ${
                    reviewFilter === 'FLAGGED' ? 'bg-amber-900/80 text-amber-200' : 'text-slate-400 hover:text-white'
                  }`}
                >
                  Flagged ({Object.values(flaggedQuestions).filter(Boolean).length})
                </button>
              </div>

              <button
                onClick={expandAllReview}
                className="px-2.5 py-1 text-xs text-slate-400 hover:text-white transition-colors cursor-pointer"
              >
                Expand All
              </button>
              <button
                onClick={collapseAllReview}
                className="px-2.5 py-1 text-xs text-slate-400 hover:text-white transition-colors cursor-pointer"
              >
                Collapse
              </button>
            </div>
          </div>

          {/* Questions Accordion List */}
          <div className="space-y-4">
            {filteredReviewQuestions.map((q, idx) => {
              const ans = userAnswers[q.id];
              const isCorr = ans === q.correctAnswer;
              const isExpanded = !!expandedReviewIds[q.id];

              return (
                <div
                  key={q.id}
                  className={`rounded-xl border transition-all ${
                    isCorr
                      ? 'border-emerald-900/60 bg-slate-950/60'
                      : 'border-red-900/60 bg-slate-950/60'
                  }`}
                >
                  {/* Accordion Header */}
                  <div
                    onClick={() => toggleExpandReview(q.id)}
                    className="flex items-center justify-between p-4 cursor-pointer hover:bg-slate-900/60 transition-colors"
                  >
                    <div className="flex items-center space-x-3 truncate pr-4">
                      <div className={`w-6 h-6 rounded-full flex items-center justify-center shrink-0 text-xs font-bold font-mono ${
                        isCorr ? 'bg-emerald-900 text-emerald-300' : 'bg-red-900 text-red-300'
                      }`}>
                        {idx + 1}
                      </div>

                      <div className="truncate">
                        <div className="flex items-center space-x-2">
                          <span className="text-xs font-bold text-slate-300 truncate">
                            {q.topic}
                          </span>
                          <span className="text-[10px] text-slate-500 font-mono">
                            {q.id}
                          </span>
                        </div>
                        <p className="text-xs text-slate-400 truncate max-w-xl">
                          {q.questionText}
                        </p>
                      </div>
                    </div>

                    <div className="flex items-center space-x-3 shrink-0">
                      {questionTimes[q.id] !== undefined && (
                        <span className="text-[11px] text-slate-500 font-mono hidden sm:inline">
                          {questionTimes[q.id]}s
                        </span>
                      )}
                      <span className={`inline-flex items-center space-x-1 text-xs font-bold px-2 py-0.5 rounded ${
                        isCorr ? 'bg-emerald-950 text-emerald-300 border border-emerald-800' : 'bg-red-950 text-red-300 border border-red-800'
                      }`}>
                        {isCorr ? <CheckCircle2 className="w-3.5 h-3.5" /> : <XCircle className="w-3.5 h-3.5" />}
                        <span>{isCorr ? 'Correct' : `Option ${ans || 'None'}`}</span>
                      </span>
                      <span className="text-slate-500 text-xs">
                        {isExpanded ? '▲' : '▼'}
                      </span>
                    </div>
                  </div>

                  {/* Expanded Solution View */}
                  {isExpanded && (
                    <div className="border-t border-slate-850 p-5 space-y-4 bg-slate-950">
                      {/* Question Text */}
                      <div className="text-sm sm:text-base text-slate-100 leading-relaxed">
                        <FormattedText text={q.questionText} />
                      </div>

                      {q.tableData && (
                        <div className="my-2 p-3 bg-slate-900 rounded-lg border border-slate-800">
                          <DataTable tableData={q.tableData} />
                        </div>
                      )}

                      {/* Options Review */}
                      <div className="space-y-2 pt-2">
                        {(['A', 'B', 'C'] as ChoiceKey[]).map(choiceKey => {
                          const isCorrectChoice = choiceKey === q.correctAnswer;
                          const isUserChoice = choiceKey === ans;
                          return (
                            <div
                              key={choiceKey}
                              className={`flex items-start space-x-3 p-3 rounded-lg border text-xs sm:text-sm ${
                                isCorrectChoice
                                  ? 'border-emerald-600 bg-emerald-950/40 text-emerald-100'
                                  : isUserChoice
                                  ? 'border-red-600 bg-red-950/40 text-red-100'
                                  : 'border-slate-850 bg-slate-900 text-slate-400'
                              }`}
                            >
                              <span className="font-bold font-mono px-1.5 py-0.5 rounded bg-slate-800 text-slate-300">
                                {choiceKey}
                              </span>
                              <div className="flex-1">
                                <FormattedText text={q.choices[choiceKey]} />
                              </div>
                              {isCorrectChoice && (
                                <span className="text-emerald-400 font-bold text-xs shrink-0">
                                  ✓ Correct Answer
                                </span>
                              )}
                              {isUserChoice && !isCorrectChoice && (
                                <span className="text-red-400 font-bold text-xs shrink-0">
                                  ✗ Your Choice
                                </span>
                              )}
                            </div>
                          );
                        })}
                      </div>

                      {/* Full CFA Explanation */}
                      <div className="pt-2 border-t border-slate-850">
                        <div className="text-xs font-bold uppercase tracking-wider text-slate-400 mb-2">
                          Explanation:
                        </div>
                        <OptionExplanationReview question={q} userAnswer={ans} />
                      </div>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      </main>
    </div>
  );
};
