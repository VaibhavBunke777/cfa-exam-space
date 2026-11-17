import React, { useState, useEffect, useRef, useCallback } from 'react';
import {
  CFATopic,
  ChoiceKey,
  ExamAttempt,
  ExamConfig,
  ExamState,
  Question,
  QuestionTiming
} from './types';
import { StorageService, InFlightExamState } from './services/storageService';
import { RandomizationService } from './services/randomizationService';
import { ScoringService } from './services/scoringService';
import { QuestionService } from './services/questionService';

// Components
import { ExamLanding } from './components/exam/ExamLanding';
import { CandidateInstructions } from './components/exam/CandidateInstructions';
import { ExamTutorial } from './components/exam/ExamTutorial';
import { ExamHeader } from './components/exam/ExamHeader';
import { QuestionPanel } from './components/exam/QuestionPanel';
import { QuestionNavigator } from './components/exam/QuestionNavigator';
import { ExamBottomBar } from './components/exam/ExamBottomBar';
import { SubmitConfirmationModal } from './components/modals/SubmitConfirmationModal';
import { ExamPausedModal } from './components/modals/ExamPausedModal';
import { BreakScreen } from './components/exam/BreakScreen';
import { FinancialCalculator } from './components/calculator/FinancialCalculator';
import { ResultsDashboard } from './components/analytics/ResultsDashboard';
import { QuestionReview } from './components/analytics/QuestionReview';
import { ExamHistoryView } from './components/analytics/ExamHistoryView';
import { QuestionBankAdmin } from './components/admin/QuestionBankAdmin';
import { TopicMasteryView } from './components/topics/TopicMasteryView';
import { PracticeQuizView } from './components/quiz/PracticeQuizView';

export const App: React.FC = () => {
  // State Machine
  const [examState, setExamState] = useState<ExamState>('NOT_STARTED');

  // Exam Configuration
  const [config, setConfig] = useState<ExamConfig>({
    mode: 'full_mock',
    realism: 'strict',
    questionCount: 180,
    session1TimeLimitSec: 8100,
    session2TimeLimitSec: 8100,
    breakDurationSec: 1800,
    randomizeQuestions: true,
    randomizeChoices: false,
    instantFeedback: false
  });

  // Questions and Active Session State
  const [session1Questions, setSession1Questions] = useState<Question[]>([]);
  const [session2Questions, setSession2Questions] = useState<Question[]>([]);
  const [activeSession, setActiveSession] = useState<1 | 2>(1);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState<number>(0);

  // User responses
  const [session1Answers, setSession1Answers] = useState<Record<string, ChoiceKey>>({});
  const [session2Answers, setSession2Answers] = useState<Record<string, ChoiceKey>>({});
  const [session1Marked, setSession1Marked] = useState<Record<string, boolean>>({});
  const [session2Marked, setSession2Marked] = useState<Record<string, boolean>>({});

  // Question Timing Map
  const [timing, setTiming] = useState<Record<string, QuestionTiming>>({});
  const currentQuestionStartTime = useRef<number>(Date.now());

  // Session Authoritative Timers
  const [session1StartedAt, setSession1StartedAt] = useState<number | null>(null);
  const [session1EndsAt, setSession1EndsAt] = useState<number | null>(null);
  const [session1SubmittedAt, setSession1SubmittedAt] = useState<number | null>(null);
  const [session1TimeSpentSec, setSession1TimeSpentSec] = useState<number>(0);

  const [session2StartedAt, setSession2StartedAt] = useState<number | null>(null);
  const [session2EndsAt, setSession2EndsAt] = useState<number | null>(null);
  const [session2SubmittedAt, setSession2SubmittedAt] = useState<number | null>(null);
  const [session2TimeSpentSec, setSession2TimeSpentSec] = useState<number>(0);

  const [breakStartedAt, setBreakStartedAt] = useState<number | null>(null);
  const [breakEndsAt, setBreakEndsAt] = useState<number | null>(null);
  const [breakTimeSpentSec, setBreakTimeSpentSec] = useState<number>(0);

  const [remainingTimerSec, setRemainingTimerSec] = useState<number>(8100);
  const [isPaused, setIsPaused] = useState<boolean>(false);
  const [pausedAt, setPausedAt] = useState<number | null>(null);
  const [totalPausedDurationMs, setTotalPausedDurationMs] = useState<number>(0);

  // Security / Analytics
  const [focusLostCount, setFocusLostCount] = useState<number>(0);

  // Modals & Panels
  const [isCalculatorOpen, setIsCalculatorOpen] = useState<boolean>(false);
  const [isNavigatorOpen, setIsNavigatorOpen] = useState<boolean>(false);
  const [isSubmitModalOpen, setIsSubmitModalOpen] = useState<boolean>(false);

  // Active / Historical Attempt result
  const [currentAttempt, setCurrentAttempt] = useState<ExamAttempt | null>(null);
  const [reviewSessionFilter, setReviewSessionFilter] = useState<'ALL' | 1 | 2>('ALL');
  const [reviewInitialQuestionIndex, setReviewInitialQuestionIndex] = useState<number>(0);
  const [practiceQuizInitialCount, setPracticeQuizInitialCount] = useState<number | undefined>(undefined);
  const [practiceQuizInitialTopic, setPracticeQuizInitialTopic] = useState<CFATopic | undefined>(undefined);
  const [practiceQuizInitialMode, setPracticeQuizInitialMode] = useState<'QUIZ' | 'REVISION'>('QUIZ');
  const activeAttemptId = useRef<string>(`CFA-${Date.now()}`);

  // Restore existing session on mount if valid
  useEffect(() => {
    const saved = StorageService.getActiveExam();
    if (saved && saved.id && saved.state !== 'NOT_STARTED' && saved.state !== 'COMPLETED') {
      activeAttemptId.current = saved.id;
      setConfig(saved.config);
      setSession1Questions(saved.session1Questions || []);
      setSession2Questions(saved.session2Questions || []);
      setSession1Answers(saved.session1Answers || {});
      setSession2Answers(saved.session2Answers || {});
      setSession1Marked(saved.session1Marked || {});
      setSession2Marked(saved.session2Marked || {});
      setTiming(saved.timing || {});
      setActiveSession(saved.activeSession || 1);
      setCurrentQuestionIndex(saved.currentQuestionIndex || 0);
      setSession1StartedAt(saved.session1StartedAt);
      setSession1EndsAt(saved.session1EndsAt);
      setSession1SubmittedAt(saved.session1SubmittedAt);
      setSession1TimeSpentSec(saved.session1TimeSpentSec || 0);
      setSession2StartedAt(saved.session2StartedAt);
      setSession2EndsAt(saved.session2EndsAt);
      setSession2SubmittedAt(saved.session2SubmittedAt);
      setSession2TimeSpentSec(saved.session2TimeSpentSec || 0);
      setBreakStartedAt(saved.breakStartedAt);
      setBreakEndsAt(saved.breakEndsAt);
      setBreakTimeSpentSec(saved.breakTimeSpentSec || 0);
      setFocusLostCount(saved.focusLostCount || 0);
      const shouldBePaused = saved.isPaused === true;
      setIsPaused(shouldBePaused);
      setPausedAt(shouldBePaused ? (saved.pausedAt || Date.now()) : null);
      setTotalPausedDurationMs(saved.totalPausedDurationMs || 0);

      // Timer self-healing:
      let remaining = saved.savedRemainingSec;
      if (saved.state === 'BREAK') {
        remaining = saved.config?.session2TimeLimitSec || 8100;
      } else if (
        (saved.activeSession === 2 || saved.state === 'SESSION_2') &&
        remaining !== undefined &&
        remaining <= 3600 &&
        (saved.session2TimeSpentSec || 0) < 1800 &&
        Object.keys(saved.session2Answers || {}).length < 20
      ) {
        remaining = Math.max(0, (saved.config?.session2TimeLimitSec || 8100) - (saved.session2TimeSpentSec || 0));
      }
      if (remaining !== undefined) {
        setRemainingTimerSec(remaining);
      }
    }
  }, []);

  // Autosave in-flight state to localStorage (Prompt #47 & #63)
  useEffect(() => {
    if (['SESSION_1', 'BREAK', 'SESSION_2'].includes(examState)) {
      // In BREAK state, Session 2 has NOT started yet; savedRemainingSec is ALWAYS the full S2 time limit!
      const effectiveSavedSec = examState === 'BREAK'
        ? (config.session2TimeLimitSec || 8100)
        : remainingTimerSec;

      const inFlight: InFlightExamState = {
        id: activeAttemptId.current,
        state: examState,
        config,
        session1Questions,
        session2Questions,
        session1Answers,
        session2Answers,
        session1Marked,
        session2Marked,
        timing,
        session1StartedAt,
        session1EndsAt,
        session1SubmittedAt,
        session1TimeSpentSec,
        session2StartedAt,
        session2EndsAt,
        session2SubmittedAt,
        session2TimeSpentSec,
        breakStartedAt,
        breakEndsAt,
        breakTimeSpentSec,
        currentQuestionIndex,
        activeSession,
        focusLostCount,
        isPaused,
        pausedAt,
        totalPausedDurationMs,
        savedRemainingSec: effectiveSavedSec
      };
      StorageService.saveActiveExam(inFlight);
    }
  }, [
    examState,
    config,
    session1Questions,
    session2Questions,
    session1Answers,
    session2Answers,
    session1Marked,
    session2Marked,
    timing,
    session1StartedAt,
    session1EndsAt,
    session1SubmittedAt,
    session1TimeSpentSec,
    session2StartedAt,
    session2EndsAt,
    session2SubmittedAt,
    session2TimeSpentSec,
    breakStartedAt,
    breakEndsAt,
    breakTimeSpentSec,
    currentQuestionIndex,
    activeSession,
    focusLostCount,
    isPaused,
    pausedAt,
    totalPausedDurationMs
  ]);

  // Window Focus & Unload Listeners (Prompt #50 & #64)
  useEffect(() => {
    const handleVisibilityChange = () => {
      if (document.hidden && ['SESSION_1', 'SESSION_2'].includes(examState)) {
        setFocusLostCount(prev => prev + 1);
      }
    };

    const handleBeforeUnload = (e: BeforeUnloadEvent) => {
      if (['SESSION_1', 'SESSION_2'].includes(examState)) {
        e.preventDefault();
        e.returnValue = 'An exam is currently in progress. Navigating away may affect your time.';
        return e.returnValue;
      }
    };

    document.addEventListener('visibilitychange', handleVisibilityChange);
    window.addEventListener('beforeunload', handleBeforeUnload);

    return () => {
      document.removeEventListener('visibilitychange', handleVisibilityChange);
      window.removeEventListener('beforeunload', handleBeforeUnload);
    };
  }, [examState]);

  // Active timer ticker (Pure discrete counter & Practice Stopwatch)
  useEffect(() => {
    if (!['SESSION_1', 'SESSION_2'].includes(examState)) return;
    if (isPaused) return;

    const interval = setInterval(() => {
      const isTimed = config.realism !== 'practice' &&
        ((activeSession === 1 && config.session1TimeLimitSec > 0) ||
         (activeSession === 2 && (config.session2TimeLimitSec || 0) > 0));

      // Always accurately increment active elapsed time spent
      if (activeSession === 1) {
        setSession1TimeSpentSec(prev => prev + 1);
      } else {
        setSession2TimeSpentSec(prev => prev + 1);
      }

      // Countdown and auto-submit for timed sessions
      if (isTimed) {
        setRemainingTimerSec(prev => {
          if (prev <= 1) {
            clearInterval(interval);
            if (activeSession === 1) {
              handleSession1AutoSubmit();
            } else {
              handleSession2AutoSubmit();
            }
            return 0;
          }
          return prev - 1;
        });
      }
    }, 1000);

    return () => clearInterval(interval);
  }, [
    examState,
    isPaused,
    activeSession,
    config.realism,
    config.session1TimeLimitSec,
    config.session2TimeLimitSec
  ]);

  // Helper to record question time upon navigation
  const recordQuestionTime = useCallback((qId: string) => {
    if (!qId) return;
    const now = Date.now();
    const elapsed = now - currentQuestionStartTime.current;
    currentQuestionStartTime.current = now;

    setTiming(prev => {
      const existing = prev[qId] || {
        openedAt: now - elapsed,
        lastVisitedAt: now,
        totalTimeSpentMs: 0,
        visitCount: 0
      };

      return {
        ...prev,
        [qId]: {
          openedAt: existing.openedAt,
          lastVisitedAt: now,
          totalTimeSpentMs: existing.totalTimeSpentMs + Math.max(0, elapsed),
          visitCount: existing.visitCount + 1
        }
      };
    });
  }, []);

  // Launch mock exam
  // Launch mock exam
  const handleStartExam = (selectedConfig: ExamConfig) => {
    // If an exam is currently active/paused in memory, save it to the multi-exam registry first!
    if (['SESSION_1', 'BREAK', 'SESSION_2'].includes(examState)) {
      const inFlight: InFlightExamState = {
        id: activeAttemptId.current,
        examKey: StorageService.getExamKey(config),
        state: examState,
        config,
        session1Questions,
        session2Questions,
        session1Answers,
        session2Answers,
        session1Marked,
        session2Marked,
        timing,
        session1StartedAt,
        session1EndsAt,
        session1SubmittedAt,
        session1TimeSpentSec,
        session2StartedAt,
        session2EndsAt,
        session2SubmittedAt,
        session2TimeSpentSec,
        breakStartedAt,
        breakEndsAt,
        breakTimeSpentSec,
        currentQuestionIndex,
        activeSession,
        focusLostCount,
        isPaused: true,
        pausedAt: Date.now(),
        totalPausedDurationMs,
        savedRemainingSec: remainingTimerSec,
        lastUpdated: Date.now()
      };
      StorageService.saveActiveExam(inFlight);
    }

    setConfig(selectedConfig);
    activeAttemptId.current = `CFA-${Date.now()}`;

    const allBank = QuestionService.getAllQuestions();
    const generated = RandomizationService.buildExamQuestions(allBank, selectedConfig);

    setSession1Questions(generated.session1);
    setSession2Questions(generated.session2);
    setSession1Answers({});
    setSession2Answers({});
    setSession1Marked({});
    setSession2Marked({});
    setTiming({});
    setFocusLostCount(0);
    const initialSession = selectedConfig.mode === 'session_2_only' ? 2 : 1;
    setActiveSession(initialSession);
    setCurrentQuestionIndex(0);
    setSession1TimeSpentSec(0);
    setSession2TimeSpentSec(0);
    setIsPaused(false);
    setPausedAt(null);
    setTotalPausedDurationMs(0);
    setRemainingTimerSec(selectedConfig.mode === 'session_2_only'
      ? (selectedConfig.session2TimeLimitSec || 8100)
      : (selectedConfig.session1TimeLimitSec || 8100));

    setExamState('INSTRUCTIONS');
  };

  const handleResumeExam = (examKeyOrId?: string) => {
    const saved = StorageService.getActiveExam(examKeyOrId);
    if (saved && saved.state) {
      activeAttemptId.current = saved.id;
      setConfig(saved.config);
      setSession1Questions(saved.session1Questions || []);
      setSession2Questions(saved.session2Questions || []);
      setSession1Answers(saved.session1Answers || {});
      setSession2Answers(saved.session2Answers || {});
      setSession1Marked(saved.session1Marked || {});
      setSession2Marked(saved.session2Marked || {});
      setTiming(saved.timing || {});
      setSession1StartedAt(saved.session1StartedAt);
      setSession1EndsAt(saved.session1EndsAt);
      setSession1SubmittedAt(saved.session1SubmittedAt);
      setSession1TimeSpentSec(saved.session1TimeSpentSec || 0);
      setSession2StartedAt(saved.session2StartedAt);
      setSession2EndsAt(saved.session2EndsAt);
      setSession2SubmittedAt(saved.session2SubmittedAt);
      setSession2TimeSpentSec(saved.session2TimeSpentSec || 0);
      setBreakStartedAt(saved.breakStartedAt);
      setBreakEndsAt(saved.breakEndsAt);
      setBreakTimeSpentSec(saved.breakTimeSpentSec || 0);
      setCurrentQuestionIndex(saved.currentQuestionIndex || 0);
      setActiveSession(saved.activeSession || 1);
      setFocusLostCount(saved.focusLostCount || 0);

      const shouldBePaused = saved.isPaused === true;
      setIsPaused(shouldBePaused);
      setPausedAt(shouldBePaused ? (saved.pausedAt || Date.now()) : null);
      setTotalPausedDurationMs(saved.totalPausedDurationMs || 0);

      let remaining = saved.savedRemainingSec;
      if (saved.state === 'BREAK') {
        remaining = saved.config?.session2TimeLimitSec || 8100;
      } else if (
        (saved.activeSession === 2 || saved.state === 'SESSION_2') &&
        remaining !== undefined &&
        remaining <= 3600 &&
        (saved.session2TimeSpentSec || 0) < 1800 &&
        Object.keys(saved.session2Answers || {}).length < 20
      ) {
        remaining = Math.max(0, (saved.config?.session2TimeLimitSec || 8100) - (saved.session2TimeSpentSec || 0));
      }

      if (remaining !== undefined) {
        setRemainingTimerSec(remaining);
      }
      setExamState(saved.state);
    }
  };

  const handleTogglePause = () => {
    if (!isPaused) {
      // Pausing: freeze timer immediately and save in-flight snapshot
      const currentRemaining = remainingTimerSec;
      const now = Date.now();
      setIsPaused(true);
      setPausedAt(now);

      if (['SESSION_1', 'BREAK', 'SESSION_2'].includes(examState)) {
        const inFlight: InFlightExamState = {
          id: activeAttemptId.current,
          examKey: StorageService.getExamKey(config),
          state: examState,
          config,
          session1Questions,
          session2Questions,
          session1Answers,
          session2Answers,
          session1Marked,
          session2Marked,
          timing,
          session1StartedAt,
          session1EndsAt,
          session1SubmittedAt,
          session1TimeSpentSec,
          session2StartedAt,
          session2EndsAt,
          session2SubmittedAt,
          session2TimeSpentSec,
          breakStartedAt,
          breakEndsAt,
          breakTimeSpentSec,
          currentQuestionIndex,
          activeSession,
          focusLostCount,
          isPaused: true,
          pausedAt: now,
          totalPausedDurationMs,
          savedRemainingSec: currentRemaining,
          lastUpdated: now
        };
        StorageService.saveActiveExam(inFlight);
      }
    } else {
      // Resuming: unfreeze timer cleanly without altering time spent
      if (pausedAt) {
        const pausedDuration = Date.now() - pausedAt;
        setTotalPausedDurationMs(prev => prev + Math.max(0, pausedDuration));
      }
      currentQuestionStartTime.current = Date.now();
      setIsPaused(false);
      setPausedAt(null);
    }
  };

  const handleReturnToDashboardFromPause = () => {
    // Keep saved state safe in storage; exit to dashboard
    if (['SESSION_1', 'BREAK', 'SESSION_2'].includes(examState)) {
      const inFlight: InFlightExamState = {
        id: activeAttemptId.current,
        examKey: StorageService.getExamKey(config),
        state: examState,
        config,
        session1Questions,
        session2Questions,
        session1Answers,
        session2Answers,
        session1Marked,
        session2Marked,
        timing,
        session1StartedAt,
        session1EndsAt,
        session1SubmittedAt,
        session1TimeSpentSec,
        session2StartedAt,
        session2EndsAt,
        session2SubmittedAt,
        session2TimeSpentSec,
        breakStartedAt,
        breakEndsAt,
        breakTimeSpentSec,
        currentQuestionIndex,
        activeSession,
        focusLostCount,
        isPaused: true,
        pausedAt: Date.now(),
        totalPausedDurationMs,
        savedRemainingSec: remainingTimerSec,
        lastUpdated: Date.now()
      };
      StorageService.saveActiveExam(inFlight);
    }
    setExamState('NOT_STARTED');
  };

  const handleResetExam = (examKeyOrId?: string) => {
    if (examKeyOrId) {
      StorageService.removeActiveExam(examKeyOrId);
    } else {
      StorageService.clearActiveExam();
    }
    setSession1Questions([]);
    setSession2Questions([]);
    setSession1Answers({});
    setSession2Answers({});
    setSession1Marked({});
    setSession2Marked({});
    setTiming({});
    setExamState('NOT_STARTED');
  };

  const handleOpenPracticeQuiz = (count?: number, topic?: CFATopic, initialMode?: 'QUIZ' | 'REVISION') => {
    setPracticeQuizInitialCount(count);
    setPracticeQuizInitialTopic(topic);
    setPracticeQuizInitialMode(initialMode || 'QUIZ');
    setExamState('PRACTICE_QUIZ');
  };

  const handleExitExamConfirm = () => {
    if (window.confirm('Are you sure you want to abandon and reset this mock exam attempt? All progress will be discarded.')) {
      handleResetExam();
    }
  };

  const handleStartSession1 = () => {
    const now = Date.now();
    setSession1StartedAt(now);

    if (config.session1TimeLimitSec > 0 && config.realism !== 'practice') {
      const durationMs = config.session1TimeLimitSec * 1000;
      setSession1EndsAt(now + durationMs);
      setRemainingTimerSec(config.session1TimeLimitSec);
    } else {
      setSession1EndsAt(null);
      setRemainingTimerSec(0);
    }

    setSession1TimeSpentSec(0);
    currentQuestionStartTime.current = now;
    setActiveSession(1);
    setCurrentQuestionIndex(0);
    setExamState('SESSION_1');
  };

  const handleStartSession2 = () => {
    const now = Date.now();
    const timeLimit = config.session2TimeLimitSec || 8100;
    setSession2StartedAt(now);

    if (timeLimit > 0 && config.realism !== 'practice') {
      const durationMs = timeLimit * 1000;
      setSession2EndsAt(now + durationMs);
      setRemainingTimerSec(timeLimit);
    } else {
      setSession2EndsAt(null);
      setRemainingTimerSec(0);
    }

    setSession2TimeSpentSec(0);
    currentQuestionStartTime.current = now;
    setActiveSession(2);
    setCurrentQuestionIndex(0);
    setExamState('SESSION_2');
  };

  const handleStartSession2Direct = (examKeyOrId?: string) => {
    if (examKeyOrId) {
      // 1. Check active in-flight exams
      const saved = StorageService.getActiveExam(examKeyOrId);
      if (saved) {
        activeAttemptId.current = saved.id;
        setConfig(saved.config);
        setSession1Questions(saved.session1Questions || []);
        setSession2Questions(saved.session2Questions || []);
        setSession1Answers(saved.session1Answers || {});
        setSession2Answers(saved.session2Answers || {});
        setSession1Marked(saved.session1Marked || {});
        setSession2Marked(saved.session2Marked || {});
        setTiming(saved.timing || {});
        setSession1StartedAt(saved.session1StartedAt);
        setSession1EndsAt(saved.session1EndsAt);
        setSession1SubmittedAt(saved.session1SubmittedAt);
        setSession1TimeSpentSec(saved.session1TimeSpentSec || 0);

        const now = Date.now();
        const timeLimit = saved.config.session2TimeLimitSec || 8100;
        const isFreshS2 = saved.state === 'BREAK' || !saved.session2StartedAt || (saved.session2TimeSpentSec || 0) === 0;

        if (isFreshS2) {
          // Starting Session 2 fresh from Break: ALWAYS 2 hours 15 minutes (8,100s)
          setSession2StartedAt(now);
          setSession2TimeSpentSec(0);
          setSession2EndsAt(timeLimit > 0 && saved.config.realism !== 'practice' ? now + timeLimit * 1000 : null);
          setRemainingTimerSec(timeLimit);
          setIsPaused(false);
          setPausedAt(null);
        } else {
          // Resuming an existing Session 2: check if savedRemainingSec was corrupted (<= 3600 while spent < 1800)
          setSession2StartedAt(saved.session2StartedAt || now);
          setSession2TimeSpentSec(saved.session2TimeSpentSec || 0);

          let s2Remaining = saved.savedRemainingSec;
          if (
            s2Remaining !== undefined &&
            s2Remaining <= 3600 &&
            (saved.session2TimeSpentSec || 0) < 1800 &&
            Object.keys(saved.session2Answers || {}).length < 20
          ) {
            s2Remaining = Math.max(0, timeLimit - (saved.session2TimeSpentSec || 0));
          } else if (s2Remaining === undefined) {
            s2Remaining = timeLimit;
          }

          setRemainingTimerSec(s2Remaining);
          setSession2EndsAt(timeLimit > 0 && saved.config.realism !== 'practice' ? now + s2Remaining * 1000 : null);

          const shouldBePaused = saved.isPaused === true;
          setIsPaused(shouldBePaused);
          setPausedAt(shouldBePaused ? (saved.pausedAt || Date.now()) : null);
        }

        currentQuestionStartTime.current = now;
        setActiveSession(2);
        setCurrentQuestionIndex(saved.state === 'SESSION_2' ? (saved.currentQuestionIndex || 0) : 0);
        setExamState('SESSION_2');
        return;
      }

      // 2. Check if a completed attempt exists in history (e.g. user completed S1 and now starts S2)
      const history = StorageService.getExamHistory();
      const num = parseInt(examKeyOrId.replace('mock-', '').replace('mock', ''), 10);
      const matchedAttempt = history.find(att => {
        if (att.id === examKeyOrId) return true;
        if (!isNaN(num) && att.config.mockExamNumber === num) return true;
        if (examKeyOrId === 'dynamic' && (att.config.mockExamNumber === 'dynamic' || !att.config.mockExamNumber)) return true;
        return false;
      });

      if (matchedAttempt) {
        const fullConfig: ExamConfig = {
          ...matchedAttempt.config,
          mode: 'full_mock',
          questionCount: 180,
          session1TimeLimitSec: 8100,
          session2TimeLimitSec: 8100
        };
        setConfig(fullConfig);
        activeAttemptId.current = matchedAttempt.id.replace('_s1', '');
        setSession1Questions(matchedAttempt.session1Questions || []);
        setSession1Answers(matchedAttempt.session1Answers || {});
        setSession1Marked(matchedAttempt.session1Marked || {});
        setSession1TimeSpentSec(matchedAttempt.session1TimeSpentSec || 0);
        setTiming(matchedAttempt.timing || {});
        setSession1StartedAt(matchedAttempt.createdAt || Date.now());
        setSession1SubmittedAt(matchedAttempt.completedAt || Date.now());

        // Get session 2 questions for this mock
        let s2Qs = matchedAttempt.session2Questions || [];
        if (!s2Qs || s2Qs.length === 0) {
          const allBank = QuestionService.getAllQuestions();
          const generated = RandomizationService.buildExamQuestions(allBank, fullConfig);
          s2Qs = generated.session2;
        }
        setSession2Questions(s2Qs);
        setSession2Answers({});
        setSession2Marked({});
        setSession2TimeSpentSec(0);

        const now = Date.now();
        setSession2StartedAt(now);
        setSession2EndsAt(now + 8100 * 1000);
        setRemainingTimerSec(8100);
        currentQuestionStartTime.current = now;
        setActiveSession(2);
        setCurrentQuestionIndex(0);
        setIsPaused(false);
        setPausedAt(null);
        setExamState('SESSION_2');
        return;
      }
    }
    handleStartSession2();
  };

  const handleSaveAndExitFromBreak = () => {
    const s2Limit = config.session2TimeLimitSec || 8100;
    const inFlight: InFlightExamState = {
      id: activeAttemptId.current,
      examKey: StorageService.getExamKey(config),
      state: 'BREAK',
      config,
      session1Questions,
      session2Questions,
      session1Answers,
      session2Answers,
      session1Marked,
      session2Marked,
      timing,
      session1StartedAt,
      session1EndsAt,
      session1SubmittedAt,
      session1TimeSpentSec,
      session2StartedAt: null,
      session2EndsAt: null,
      session2SubmittedAt: null,
      session2TimeSpentSec: 0,
      breakStartedAt,
      breakEndsAt,
      breakTimeSpentSec,
      currentQuestionIndex: 0,
      activeSession: 2,
      focusLostCount,
      isPaused: true,
      pausedAt: Date.now(),
      totalPausedDurationMs,
      savedRemainingSec: s2Limit,
      lastUpdated: Date.now()
    };
    StorageService.saveActiveExam(inFlight);
    setRemainingTimerSec(s2Limit);
    setExamState('NOT_STARTED');
  };

  // Answer selection
  const handleSelectAnswer = (choice: ChoiceKey) => {
    const currentQ = activeSession === 1
      ? session1Questions[currentQuestionIndex]
      : session2Questions[currentQuestionIndex];

    if (!currentQ) return;

    if (activeSession === 1) {
      setSession1Answers(prev => ({ ...prev, [currentQ.id]: choice }));
    } else {
      setSession2Answers(prev => ({ ...prev, [currentQ.id]: choice }));
    }
  };

  // Toggle mark for review
  const handleToggleMark = () => {
    const currentQ = activeSession === 1
      ? session1Questions[currentQuestionIndex]
      : session2Questions[currentQuestionIndex];

    if (!currentQ) return;

    if (activeSession === 1) {
      setSession1Marked(prev => ({ ...prev, [currentQ.id]: !prev[currentQ.id] }));
    } else {
      setSession2Marked(prev => ({ ...prev, [currentQ.id]: !prev[currentQ.id] }));
    }
  };

  // Question navigation
  const activeQuestions = activeSession === 1 ? session1Questions : session2Questions;

  const navigateToQuestion = (targetIdx: number) => {
    if (targetIdx < 0 || targetIdx >= activeQuestions.length) return;
    const currentQ = activeQuestions[currentQuestionIndex];
    if (currentQ) {
      recordQuestionTime(currentQ.id);
    }
    setCurrentQuestionIndex(targetIdx);
  };

  const handlePrev = () => {
    if (currentQuestionIndex > 0) {
      navigateToQuestion(currentQuestionIndex - 1);
    }
  };

  const handleNext = () => {
    if (currentQuestionIndex < activeQuestions.length - 1) {
      navigateToQuestion(currentQuestionIndex + 1);
    }
  };

  // Submissions
  const handleSession1AutoSubmit = () => {
    const currentQ = session1Questions[currentQuestionIndex];
    if (currentQ) recordQuestionTime(currentQ.id);

    setSession1SubmittedAt(Date.now());
    setIsSubmitModalOpen(false);

    if (config.mode === 'session_1_only' || config.mode === 'topic_mock' || session2Questions.length === 0) {
      finalizeExam();
    } else {
      // 1. Immediately evaluate and archive Session 1 attempt to Exam History!
      // This guarantees Mock 1 Session 1 is NEVER lost even if Session 2 is paused or another test starts!
      const interimResult = ScoringService.evaluateExam(
        session1Questions,
        [],
        session1Answers,
        {},
        timing,
        session1TimeSpentSec,
        0
      );
      const interimAttempt: ExamAttempt = {
        id: `${activeAttemptId.current}_s1`,
        name: config.mockExamNumber && config.mockExamNumber !== 'dynamic'
          ? `CFA Level I — Mock ${config.mockExamNumber} (Session 1)`
          : `CFA Level I Mock (Session 1)`,
        createdAt: session1StartedAt || Date.now(),
        completedAt: Date.now(),
        config: { ...config, mode: 'session_1_only' },
        session1Questions,
        session2Questions: [],
        session1Answers,
        session2Answers: {},
        session1Marked,
        session2Marked: {},
        timing,
        session1TimeSpentSec,
        session2TimeSpentSec: 0,
        breakTimeSpentSec: 0,
        focusLostCount,
        result: interimResult
      };
      StorageService.saveExamAttempt(interimAttempt);

      // 2. Persist in-flight state as BREAK in active exams map
      const breakInFlight: InFlightExamState = {
        id: activeAttemptId.current,
        examKey: StorageService.getExamKey(config),
        state: 'BREAK',
        config,
        session1Questions,
        session2Questions,
        session1Answers,
        session2Answers: {},
        session1Marked,
        session2Marked: {},
        timing,
        session1StartedAt,
        session1EndsAt,
        session1SubmittedAt: Date.now(),
        session1TimeSpentSec,
        session2StartedAt: null,
        session2EndsAt: null,
        session2SubmittedAt: null,
        session2TimeSpentSec: 0,
        breakStartedAt: Date.now(),
        breakEndsAt: null,
        breakTimeSpentSec: 0,
        currentQuestionIndex: 0,
        activeSession: 2,
        focusLostCount,
        isPaused: true,
        pausedAt: Date.now(),
        totalPausedDurationMs: 0,
        savedRemainingSec: config.session2TimeLimitSec || 8100,
        lastUpdated: Date.now()
      };
      StorageService.saveActiveExam(breakInFlight);

      const s2Limit = config.session2TimeLimitSec || 8100;
      setRemainingTimerSec(s2Limit);
      setActiveSession(2);
      setCurrentQuestionIndex(0);
      setSession2TimeSpentSec(0);
      setSession2StartedAt(null);
      setSession2EndsAt(null);
      setIsPaused(false);
      setExamState('BREAK');
    }
  };

  const handleSession2AutoSubmit = () => {
    const currentQ = session2Questions[currentQuestionIndex];
    if (currentQ) recordQuestionTime(currentQ.id);

    setSession2SubmittedAt(Date.now());
    setIsSubmitModalOpen(false);
    finalizeExam();
  };

  const handleConfirmSubmit = () => {
    if (activeSession === 1) {
      handleSession1AutoSubmit();
    } else {
      handleSession2AutoSubmit();
    }
  };

  const finalizeExam = () => {
    const evaluated = ScoringService.evaluateExam(
      session1Questions,
      session2Questions,
      session1Answers,
      session2Answers,
      timing,
      session1TimeSpentSec,
      session2TimeSpentSec
    );

    const attempt: ExamAttempt = {
      id: activeAttemptId.current,
      name: config.mode === 'topic_mock' && config.topicName
        ? `${config.topicName} — Mock ${config.topicMockNumber || 1} (${new Date().toLocaleDateString()})`
        : config.mockExamNumber && config.mockExamNumber !== 'dynamic'
        ? `CFA Level I — Mock ${config.mockExamNumber} (${new Date().toLocaleDateString()})`
        : `CFA Level I Mock (${new Date().toLocaleDateString()})`,
      createdAt: session1StartedAt || Date.now(),
      completedAt: Date.now(),
      config,
      session1Questions,
      session2Questions,
      session1Answers,
      session2Answers,
      session1Marked,
      session2Marked,
      timing,
      session1TimeSpentSec,
      session2TimeSpentSec,
      breakTimeSpentSec,
      focusLostCount,
      result: evaluated
    };

    StorageService.saveExamAttempt(attempt);
    const examKey = StorageService.getExamKey(config);
    StorageService.removeActiveExam(examKey);
    StorageService.removeActiveExam(activeAttemptId.current);
    setCurrentAttempt(attempt);
    setExamState('RESULTS');
  };

  // Keyboard controls during examination (Prompt #22)
  useEffect(() => {
    if (!['SESSION_1', 'SESSION_2'].includes(examState)) return;

    const handleKeyDown = (e: KeyboardEvent) => {
      // Don't intercept if typing in input
      if (['INPUT', 'TEXTAREA', 'SELECT'].includes((e.target as HTMLElement).tagName)) {
        return;
      }

      // Do NOT intercept if modifier keys like Cmd or Ctrl are pressed (e.g. Cmd+C to copy text)
      if (e.metaKey || e.ctrlKey || e.altKey) {
        return;
      }

      if (e.key === 'ArrowLeft') {
        handlePrev();
      } else if (e.key === 'ArrowRight') {
        handleNext();
      } else if (e.key === 'a' || e.key === 'A') {
        handleSelectAnswer('A');
      } else if (e.key === 'b' || e.key === 'B') {
        handleSelectAnswer('B');
      } else if (e.key === 'c' || e.key === 'C') {
        handleSelectAnswer('C');
      } else if (e.key === 'm' || e.key === 'M') {
        handleToggleMark();
      } else if (e.key === 'Escape') {
        if (isSubmitModalOpen) setIsSubmitModalOpen(false);
        if (isCalculatorOpen) setIsCalculatorOpen(false);
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [
    examState,
    currentQuestionIndex,
    activeQuestions.length,
    isSubmitModalOpen,
    isCalculatorOpen
  ]);

  // View Routing Render
  return (
    <div className="min-h-screen bg-slate-50 flex flex-col font-sans">
      {/* 1. Landing Page */}
      {examState === 'NOT_STARTED' && (
        <ExamLanding
          onStartExam={handleStartExam}
          onResumeExam={handleResumeExam}
          onStartSession2Direct={handleStartSession2Direct}
          onResetExam={handleResetExam}
          onViewAnalysis={(attempt) => {
            setCurrentAttempt(attempt);
            setExamState('RESULTS');
          }}
          onOpenTopicMastery={() => setExamState('TOPIC_MASTERY')}
          onOpenPracticeQuiz={handleOpenPracticeQuiz}
          onViewInstructions={() => setExamState('INSTRUCTIONS')}
          onViewHistory={() => setExamState('HISTORY')}
          onOpenAdmin={() => setExamState('ADMIN')}
        />
      )}

      {/* 1.5 Topic Mastery Center */}
      {examState === 'TOPIC_MASTERY' && (
        <TopicMasteryView
          onStartExam={handleStartExam}
          onResumeExam={handleResumeExam}
          onViewAnalysis={(attempt) => {
            setCurrentAttempt(attempt);
            setExamState('RESULTS');
          }}
          onBackToHome={() => setExamState('NOT_STARTED')}
          onOpenPracticeQuiz={handleOpenPracticeQuiz}
        />
      )}

      {/* 1.75 Rapid Practice & Learn Quiz Section */}
      {examState === 'PRACTICE_QUIZ' && (
        <PracticeQuizView
          onBackToHome={() => setExamState('NOT_STARTED')}
          initialQuestionCount={practiceQuizInitialCount || 20}
          initialTopic={practiceQuizInitialTopic}
          initialMode={practiceQuizInitialMode}
        />
      )}

      {/* 2. Instructions Screen */}
      {examState === 'INSTRUCTIONS' && (
        <CandidateInstructions
          onProceedToTutorial={() => setExamState('TUTORIAL')}
          onBackToLanding={() => setExamState('NOT_STARTED')}
        />
      )}

      {/* 3. Interactive Software Tutorial */}
      {examState === 'TUTORIAL' && (
        <ExamTutorial
          onCompleteTutorial={() => (config.mode === 'session_2_only' ? handleStartSession2() : handleStartSession1())}
        />
      )}

      {/* 4. Active Exam (Session 1 or Session 2) */}
      {['SESSION_1', 'SESSION_2'].includes(examState) && activeQuestions.length > 0 && (
        <div className="flex flex-1 flex-col min-h-screen">
          {/* Top Exam CBT Header */}
          <ExamHeader
            sessionNum={activeSession}
            currentQuestionIndex={currentQuestionIndex}
            totalQuestions={activeQuestions.length}
            remainingSeconds={remainingTimerSec}
            timeSpentSec={activeSession === 1 ? session1TimeSpentSec : session2TimeSpentSec}
            isPaused={isPaused}
            onTogglePause={handleTogglePause}
            onOpenCalculator={() => setIsCalculatorOpen(true)}
            onToggleNavigator={() => setIsNavigatorOpen(!isNavigatorOpen)}
            onExitExam={handleExitExamConfirm}
            config={config}
          />

          {/* Main Question + Navigator Flex Layout */}
          <div className="flex flex-1 overflow-hidden relative">
            <main className="flex-1 overflow-y-auto pb-20">
              <QuestionPanel
                question={activeQuestions[currentQuestionIndex]}
                questionIndex={currentQuestionIndex}
                totalQuestions={activeQuestions.length}
                selectedAnswer={
                  activeSession === 1
                    ? session1Answers[activeQuestions[currentQuestionIndex]?.id]
                    : session2Answers[activeQuestions[currentQuestionIndex]?.id]
                }
                onSelectAnswer={handleSelectAnswer}
                instantFeedback={config.instantFeedback}
              />
            </main>

            {/* Question Navigator Drawer */}
            <QuestionNavigator
              questions={activeQuestions}
              currentIndex={currentQuestionIndex}
              answers={activeSession === 1 ? session1Answers : session2Answers}
              marked={activeSession === 1 ? session1Marked : session2Marked}
              onSelectQuestion={navigateToQuestion}
              isOpen={isNavigatorOpen}
              onClose={() => setIsNavigatorOpen(false)}
            />
          </div>

          {/* Bottom Navigation & Submission Toolbar */}
          <ExamBottomBar
            currentIndex={currentQuestionIndex}
            totalQuestions={activeQuestions.length}
            isMarked={
              activeSession === 1
                ? !!session1Marked[activeQuestions[currentQuestionIndex]?.id]
                : !!session2Marked[activeQuestions[currentQuestionIndex]?.id]
            }
            onToggleMark={handleToggleMark}
            onPrev={handlePrev}
            onNext={handleNext}
            onSubmitSession={() => setIsSubmitModalOpen(true)}
            answeredCount={
              Object.keys(activeSession === 1 ? session1Answers : session2Answers).length
            }
            markedCount={
              Object.values(activeSession === 1 ? session1Marked : session2Marked).filter(Boolean).length
            }
          />

          {/* Submission Confirmation Modal */}
          <SubmitConfirmationModal
            isOpen={isSubmitModalOpen}
            sessionNum={activeSession}
            totalQuestions={activeQuestions.length}
            answeredCount={
              Object.keys(activeSession === 1 ? session1Answers : session2Answers).length
            }
            markedCount={
              Object.values(activeSession === 1 ? session1Marked : session2Marked).filter(Boolean).length
            }
            onConfirmSubmit={handleConfirmSubmit}
            onReviewUnanswered={() => {
              setIsSubmitModalOpen(false);
              const firstUnanswered = activeQuestions.findIndex(
                q => !(activeSession === 1 ? session1Answers[q.id] : session2Answers[q.id])
              );
              if (firstUnanswered !== -1) {
                navigateToQuestion(firstUnanswered);
              }
            }}
            onCancel={() => setIsSubmitModalOpen(false)}
          />

          {/* Financial Calculator Modal Panel */}
          <FinancialCalculator
            isOpen={isCalculatorOpen}
            onClose={() => setIsCalculatorOpen(false)}
          />

          {/* Exam Paused Full-Screen Overlay Modal */}
          <ExamPausedModal
            isOpen={isPaused}
            onResume={handleTogglePause}
            onReturnToHome={handleReturnToDashboardFromPause}
            remainingSeconds={remainingTimerSec}
            sessionNum={activeSession}
            currentQuestionIndex={currentQuestionIndex}
            totalQuestions={activeQuestions.length}
            answeredCount={
              Object.keys(activeSession === 1 ? session1Answers : session2Answers).length
            }
            markedCount={
              Object.values(activeSession === 1 ? session1Marked : session2Marked).filter(Boolean).length
            }
            config={config}
          />
        </div>
      )}

      {/* 5. Break Screen */}
      {examState === 'BREAK' && (
        <BreakScreen
          session1Questions={session1Questions}
          session1Answers={session1Answers}
          session1Marked={session1Marked}
          session1TimeSpentSec={session1TimeSpentSec}
          timing={timing}
          config={config}
          onStartSession2={handleStartSession2}
          onSaveAndExit={handleSaveAndExitFromBreak}
        />
      )}

      {/* 6. Results Dashboard */}
      {examState === 'RESULTS' && currentAttempt && (
        <ResultsDashboard
          attempt={currentAttempt}
          onReviewQuestions={(sessionFilter?: 'ALL' | 1 | 2, questionIndex?: number) => {
            setReviewSessionFilter(sessionFilter || 'ALL');
            if (questionIndex !== undefined) {
              setReviewInitialQuestionIndex(questionIndex);
            } else {
              setReviewInitialQuestionIndex(0);
            }
            setExamState('REVIEW');
          }}
          onRetakeExam={() => handleStartExam(config)}
          onReturnHome={() => {
            if (currentAttempt?.config?.mode === 'topic_mock') {
              setExamState('TOPIC_MASTERY');
            } else {
              setExamState('NOT_STARTED');
            }
          }}
        />
      )}

      {/* 7. Question Review Screen */}
      {examState === 'REVIEW' && currentAttempt && (
        <QuestionReview
          attempt={currentAttempt}
          initialSessionFilter={reviewSessionFilter}
          initialQuestionIndex={reviewInitialQuestionIndex}
          onBackToResults={() => setExamState('RESULTS')}
        />
      )}

      {/* 8. Exam History View */}
      {examState === 'HISTORY' && (
        <ExamHistoryView
          onSelectAttempt={att => {
            setCurrentAttempt(att);
            setExamState('RESULTS');
          }}
          onBackToHome={() => setExamState('NOT_STARTED')}
        />
      )}

      {/* 9. Question Bank Admin */}
      {examState === 'ADMIN' && (
        <QuestionBankAdmin onBackToHome={() => setExamState('NOT_STARTED')} />
      )}
    </div>
  );
};
