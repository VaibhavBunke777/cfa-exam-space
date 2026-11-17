import React, { useState, useEffect, useMemo } from 'react';
import {
  Play,
  BookOpen,
  History,
  Settings,
  Sliders,
  RotateCcw,
  Target,
  CheckCircle2,
  Award,
  Coffee,
  ArrowRight,
  Clock,
  BarChart3,
  Bookmark,
  ExternalLink,
  ChevronDown,
  ChevronUp,
  Search,
  Sparkles,
  Filter,
  CheckSquare,
  Square,
  TrendingUp,
  AlertTriangle,
  Zap
} from 'lucide-react';
import { CFATopic, ExamAttempt, ExamConfig, ExamMode, ExamRealismMode, QuestionDifficulty } from '../../types';
import { StorageService, InFlightExamState } from '../../services/storageService';
import { ScoringService } from '../../services/scoringService';
import { SecretSauceModal } from '../modals/SecretSauceModal';
import { LOSAnalysisService, CollectiveLOSAnalysis } from '../../services/losAnalysisService';

interface ExamLandingProps {
  onStartExam: (config: ExamConfig) => void;
  onResumeExam?: (examKeyOrId?: string) => void;
  onStartSession2Direct?: (examKeyOrId?: string) => void;
  onResetExam?: (examKeyOrId?: string) => void;
  onViewAnalysis?: (attempt: ExamAttempt) => void;
  onOpenTopicMastery: () => void;
  onOpenPracticeQuiz: (initialCount?: number, topic?: CFATopic, initialMode?: 'QUIZ' | 'REVISION') => void;
  onViewInstructions: () => void;
  onViewHistory: () => void;
  onOpenAdmin: () => void;
}

export const ExamLanding: React.FC<ExamLandingProps> = ({
  onStartExam,
  onResumeExam,
  onStartSession2Direct,
  onResetExam,
  onViewAnalysis,
  onOpenTopicMastery,
  onOpenPracticeQuiz,
  onViewInstructions,
  onViewHistory,
  onOpenAdmin
}) => {
  // Configuration options
  const [selectedMockNum, setSelectedMockNum] = useState<1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 'dynamic'>(1);
  const [mode, setMode] = useState<ExamMode>('full_mock');
  const [realism, setRealism] = useState<ExamRealismMode>('strict');
  const [customQuestionCount, setCustomQuestionCount] = useState<number>(30);
  const [randomizeQuestions, setRandomizeQuestions] = useState<boolean>(true);
  const [randomizeChoices, setRandomizeChoices] = useState<boolean>(false);
  const [selectedTopics] = useState<CFATopic[]>([]);
  const [selectedDifficulty] = useState<QuestionDifficulty | 'Mixed'>('Mixed');
  const [showConfigModal, setShowConfigModal] = useState<boolean>(false);
  const [showSecretSauceModal, setShowSecretSauceModal] = useState<boolean>(false);
  const [activeExams, setActiveExams] = useState<InFlightExamState[]>([]);
  const [examHistory, setExamHistory] = useState<ExamAttempt[]>([]);

  useEffect(() => {
    const all = StorageService.getAllActiveExams();
    setActiveExams(all);
    setExamHistory(StorageService.getExamHistory());
  }, []);

  // 2,810 Question Bank Progress Stats
  const bankStats = useMemo(() => StorageService.getQuestionBankProgressStats(), [examHistory]);

  // Mock filter selection for collective LOS analysis
  const [selectedMockFilterIds, setSelectedMockFilterIds] = useState<string[]>([]);
  const [showCompareWithLastMock, setShowCompareWithLastMock] = useState<boolean>(true);
  const [losListLimit, setLosListLimit] = useState<15 | 25 | 'ALL'>(15);
  const [minQuestionsThreshold, setMinQuestionsThreshold] = useState<number>(1);

  // Collective Schweser Secret Sauce LOS analysis across all tests or filtered mocks
  const collectiveLOS: CollectiveLOSAnalysis = useMemo(() => {
    return LOSAnalysisService.analyzeCollectiveLOS(
      examHistory,
      activeExams,
      selectedMockFilterIds.length > 0 ? selectedMockFilterIds : undefined
    );
  }, [examHistory, activeExams, selectedMockFilterIds]);

  const [collectiveLOSFilterTab, setCollectiveLOSFilterTab] = useState<'WEAK' | 'ALL'>('WEAK');
  const [collectiveLOSTopicFilter, setCollectiveLOSTopicFilter] = useState<string>('ALL');
  const [collectiveLOSSearchQuery, setCollectiveLOSSearchQuery] = useState<string>('');
  const [isCollectiveLOSExpanded, setIsCollectiveLOSExpanded] = useState<boolean>(true);

  const handleToggleMockFilter = (mockId: string) => {
    if (selectedMockFilterIds.length === 0) {
      // Transition from "All selected" to all except the toggled one
      const allIds = collectiveLOS.availableMocks.map(m => m.id);
      setSelectedMockFilterIds(allIds.filter(id => id !== mockId));
    } else if (selectedMockFilterIds.includes(mockId)) {
      const next = selectedMockFilterIds.filter(id => id !== mockId);
      setSelectedMockFilterIds(next);
    } else {
      setSelectedMockFilterIds([...selectedMockFilterIds, mockId]);
    }
  };

  const isMockActiveInFilter = (mockId: string) => {
    if (selectedMockFilterIds.length === 0) return true;
    return selectedMockFilterIds.includes(mockId);
  };

  const displayedCollectiveLOS = useMemo(() => {
    let list = collectiveLOSFilterTab === 'WEAK' ? collectiveLOS.topWeakestLOS : collectiveLOS.allTestedLOS;

    if (collectiveLOSTopicFilter !== 'ALL') {
      list = list.filter(item => item.los.topic === collectiveLOSTopicFilter);
    }

    // Filter by respectable sample size threshold
    if (minQuestionsThreshold > 1) {
      list = list.filter(item => item.total >= minQuestionsThreshold);
    }

    if (collectiveLOSSearchQuery.trim()) {
      const q = collectiveLOSSearchQuery.toLowerCase().trim();
      list = list.filter(item =>
        item.los.id.toLowerCase().includes(q) ||
        item.los.title.toLowerCase().includes(q) ||
        item.los.topic.toLowerCase().includes(q) ||
        item.los.chapter.toLowerCase().includes(q)
      );
    }

    // Strictly arrange in descending order of highest ratio of incorrect answers to total questions
    list = [...list].sort((a, b) => {
      if (b.errorRatio !== a.errorRatio) return b.errorRatio - a.errorRatio;
      if (b.incorrect !== a.incorrect) return b.incorrect - a.incorrect;
      if (b.total !== a.total) return b.total - a.total;
      return a.los.number - b.los.number;
    });

    // Apply Top 15 / Top 25 limit selector
    if (losListLimit !== 'ALL') {
      list = list.slice(0, losListLimit);
    }

    return list;
  }, [
    collectiveLOS,
    collectiveLOSFilterTab,
    collectiveLOSTopicFilter,
    collectiveLOSSearchQuery,
    minQuestionsThreshold,
    losListLimit
  ]);

  const collectiveOverallPct = useMemo(() => {
    const totalQ = collectiveLOS.totalQuestionsAnalyzed;
    const totalCorrect = collectiveLOS.allTestedLOS.reduce((sum, l) => sum + l.correct, 0);
    return totalQ > 0 ? Math.round((totalCorrect / totalQ) * 100) : 0;
  }, [collectiveLOS]);

  const handleLaunchMock = (customMode?: ExamMode, specificMockNum?: 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 'dynamic') => {
    const selectedMode = customMode || mode;
    const mockNum = specificMockNum || selectedMockNum;
    let count = 180;
    let s1Time = 8100; // 135 min
    let s2Time = 8100; // 135 min

    if (selectedMode === 'session_1_only') {
      count = 90;
      s1Time = 8100;
      s2Time = 0;
    } else if (selectedMode === 'session_2_only') {
      count = 90;
      s1Time = 0;
      s2Time = 8100;
    } else if (selectedMode === 'custom_practice') {
      count = customQuestionCount;
      s1Time = realism === 'practice' ? 0 : Math.round(count * 90);
      s2Time = 0;
    }

    const isStandardMock = selectedMode === 'full_mock' || selectedMode === 'session_1_only' || selectedMode === 'session_2_only' || (mockNum && mockNum !== 'dynamic');
    const effectiveRandomizeChoices = isStandardMock ? false : randomizeChoices;

    const config: ExamConfig = {
      mockExamNumber: mockNum,
      mode: selectedMode,
      realism: realism,
      questionCount: count,
      session1TimeLimitSec: s1Time,
      session2TimeLimitSec: s2Time,
      breakDurationSec: 1800, // 30 min
      randomizeQuestions,
      randomizeChoices: effectiveRandomizeChoices,
      instantFeedback: realism === 'practice',
      customTopics: selectedTopics.length > 0 ? selectedTopics : undefined,
      customDifficulty: selectedDifficulty
    };

    onStartExam(config);
  };

  const handleDiscardExam = (examKeyOrId: string, examTitle: string) => {
    if (window.confirm(`Are you sure you want to discard and reset your in-progress ${examTitle}? All active progress will be lost.`)) {
      StorageService.removeActiveExam(examKeyOrId);
      setActiveExams(StorageService.getAllActiveExams());
      if (onResetExam) onResetExam(examKeyOrId);
    }
  };

  const handleRestoreUserProgress = () => {
    StorageService.restoreUserLostProgress(true);
    setActiveExams(StorageService.getAllActiveExams());
    setExamHistory(StorageService.getExamHistory());
  };

  // Helper to get historical accuracy and completion status for each full mock
  const getMockHistoryInfo = (mockId: 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 'dynamic') => {
    const matching = examHistory.filter(att => {
      if (mockId === 'dynamic') {
        return att.config.mockExamNumber === 'dynamic' || (!att.config.mockExamNumber && att.config.mode === 'full_mock');
      }
      return att.config.mockExamNumber === mockId;
    });

    if (matching.length === 0) return null;

    // Full mock attempt (both sessions or mode full_mock with s2 Qs)
    const fullMock = matching.find(m => m.config.mode === 'full_mock' && ((m.session2Questions?.length || 0) > 0 || (m.result?.session2?.total || 0) > 0));
    const s1Only = matching.find(m => m.config.mode === 'session_1_only' || (!m.session2Questions || m.session2Questions.length === 0));
    const latest = fullMock || matching[0];
    const bestScore = Math.max(...matching.map(m => m.result?.overall.scorePercent ?? 0));
    const isFullMock = !!fullMock;
    const isS1Only = latest.config.mode === 'session_1_only' && !fullMock;

    return {
      completedCount: matching.length,
      latestAccuracy: latest.result?.overall.scorePercent ?? 0,
      bestAccuracy: bestScore,
      correct: latest.result?.overall.correct ?? 0,
      total: latest.result?.overall.total ?? (isS1Only ? 90 : 180),
      date: new Date(latest.completedAt).toLocaleDateString(),
      isS1Only,
      isFullMock,
      attempt: latest,
      fullMockAttempt: fullMock,
      s1Attempt: s1Only || matching.find(m => m.id.endsWith('_s1')) || latest
    };
  };

  const getMockActiveInfo = (mockId: 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 'dynamic') => {
    return activeExams.find(exam => {
      if (mockId === 'dynamic') {
        return exam.config.mockExamNumber === 'dynamic' || (!exam.config.mockExamNumber && exam.config.mode === 'full_mock');
      }
      return exam.config.mockExamNumber === mockId;
    });
  };

  const mockOptions: { id: 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 'dynamic'; title: string; subtitle: string; desc: string; badge?: string }[] = [
    {
      id: 1,
      title: 'Mock Exam 1',
      subtitle: 'Official Mock 1',
      desc: '180 official questions • 2 Sessions • CFA Institute February 2025 Mock 1.'
    },
    {
      id: 2,
      title: 'Mock Exam 2',
      subtitle: 'Official Mock 2',
      desc: '180 official questions • 2 Sessions • CFA Institute February 2025 Mock 2.'
    },
    {
      id: 3,
      title: 'Mock Exam 3',
      subtitle: 'Official Mock 3',
      desc: '180 official questions • 2 Sessions • CFA Institute February 2025 Mock 3.'
    },
    {
      id: 4,
      title: 'Mock Exam 4',
      subtitle: 'Official Mock 4',
      desc: '180 official questions • 2 Sessions • CFA Institute February 2025 Mock 4.'
    },
    {
      id: 5,
      title: 'Mock Exam 5',
      subtitle: 'Official Mock 5',
      desc: '180 official questions • 2 Sessions • CFA Institute February 2025 Mock 5.',
      badge: 'Advanced'
    },
    {
      id: 6,
      title: 'Mock Exam 6',
      subtitle: 'Comprehensive Mock 6',
      desc: '180 unique questions • 2 Sessions • 2026 Official Topic Weights • 100% Unique.'
    },
    {
      id: 7,
      title: 'Mock Exam 7',
      subtitle: 'Comprehensive Mock 7',
      desc: '180 unique questions • 2 Sessions • 2026 Official Topic Weights • 100% Unique.'
    },
    {
      id: 8,
      title: 'Mock Exam 8',
      subtitle: 'Comprehensive Mock 8',
      desc: '180 unique questions • 2 Sessions • 2026 Official Topic Weights • 100% Unique.'
    },
    {
      id: 9,
      title: 'Mock Exam 9',
      subtitle: 'Comprehensive Mock 9',
      desc: '180 unique questions • 2 Sessions • 2026 Official Topic Weights • 100% Unique.'
    },
    {
      id: 10,
      title: 'Mock Exam 10',
      subtitle: 'Comprehensive Mock 10',
      desc: '180 unique questions • 2 Sessions • 2026 Official Topic Weights • 100% Unique.',
      badge: 'Advanced'
    },
    {
      id: 'dynamic',
      title: 'Dynamic Mixed Mock',
      subtitle: 'Adaptive Question Draw',
      desc: 'Draws 180 balanced questions across the complete 2,810+ question official bank with topic weighting.',
      badge: '2,810+ Q Bank'
    }
  ];

  return (
    <div className="min-h-screen bg-slate-100 flex flex-col justify-between text-slate-900">
      {/* Top Banner Header */}
      <header className="border-b border-slate-300 bg-slate-900 px-6 py-4 text-white shadow-md">
        <div className="mx-auto flex max-w-6xl items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-blue-600 font-bold text-white shadow-sm">
              CFA
            </div>
            <div>
              <span className="text-base font-bold tracking-wide">CFA Level I Mock Examination</span>
              <span className="ml-2 rounded bg-blue-950 px-2 py-0.5 text-xs text-blue-300 font-mono border border-blue-800">
                2026 Simulation
              </span>
            </div>
          </div>

          <div className="flex items-center space-x-2 sm:space-x-3">
            <button
              onClick={() => {
                const el = document.getElementById('collective-weak-los-card');
                el?.scrollIntoView({ behavior: 'smooth' });
              }}
              className="flex items-center space-x-1.5 rounded-lg border border-indigo-500 bg-indigo-900/90 hover:bg-indigo-800 px-3 py-1.5 text-xs font-bold text-white transition-colors shadow-xs cursor-pointer"
              title="Jump to Schweser Secret Sauce Collective Weak LOS Diagnostic"
            >
              <Bookmark className="w-4 h-4 text-amber-300" />
              <span>Weak LOS Diagnostic</span>
              {collectiveLOS.totalWeakLOSCount > 0 && (
                <span className="ml-1 rounded-full bg-rose-500 text-white text-[10px] px-1.5 py-0.2 font-mono">
                  {collectiveLOS.totalWeakLOSCount}
                </span>
              )}
            </button>
            <button
              onClick={() => onOpenPracticeQuiz()}
              className="flex items-center space-x-1.5 rounded-lg border border-amber-400 bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-400 hover:to-orange-400 px-3 py-1.5 text-xs font-black text-white transition-all shadow-xs cursor-pointer"
              title="Practice & Learn Quiz with Instant Answer Reveal from all 2,810 Questions"
            >
              <Zap className="w-4 h-4 fill-white text-white" />
              <span>Rapid Learn Quiz</span>
            </button>
            <button
              onClick={onOpenTopicMastery}
              className="flex items-center space-x-1.5 rounded-lg border border-blue-500 bg-blue-600 px-3 py-1.5 text-xs font-bold text-white hover:bg-blue-500 transition-colors shadow-xs"
            >
              <Target className="w-4 h-4 text-white" />
              <span>Topic Mastery (10 Topics)</span>
            </button>
            <button
              onClick={onViewHistory}
              className="flex items-center space-x-1.5 rounded-lg border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-semibold text-slate-200 hover:bg-slate-700 transition-colors"
            >
              <History className="w-4 h-4 text-slate-400" />
              <span className="hidden sm:inline">Exam History</span>
            </button>
            <button
              onClick={handleRestoreUserProgress}
              className="flex items-center space-x-1.5 rounded-lg border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-semibold text-slate-200 hover:bg-slate-700 transition-colors"
              title="Restore previous Mock 1 progress and paused tests"
            >
              <RotateCcw className="w-4 h-4 text-emerald-400" />
              <span className="hidden sm:inline">Restore Progress</span>
            </button>
            <button
              onClick={onOpenAdmin}
              className="flex items-center space-x-1.5 rounded-lg border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-semibold text-slate-200 hover:bg-slate-700 transition-colors"
            >
              <Settings className="w-4 h-4 text-slate-400" />
              <span className="hidden sm:inline">Question Bank</span>
            </button>
          </div>
        </div>
      </header>

      {/* Main Container */}
      <main className="mx-auto max-w-6xl px-4 py-8 sm:px-6 lg:px-8 space-y-6 flex-1">
        {/* Active / In-Progress & Paused Assessments */}
        {activeExams.length > 0 && (
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-2">
                <span className="flex h-2.5 w-2.5 rounded-full bg-blue-600 animate-pulse" />
                <h2 className="text-base font-bold text-slate-900 tracking-tight">
                  Active & Paused Assessments ({activeExams.length})
                </h2>
              </div>
              <p className="text-xs text-slate-500 hidden sm:block">
                Your progress and frozen timers are securely preserved. Resume anytime.
              </p>
            </div>

            <div className="grid grid-cols-1 gap-4">
              {activeExams.map(exam => {
                const key = exam.examKey || exam.id;
                const isBreak = exam.state === 'BREAK';
                const title = exam.config.mode === 'topic_mock' && exam.config.topicName
                  ? `${exam.config.topicName} — Topic Mock ${exam.config.topicMockNumber || 1}`
                  : exam.config.mockExamNumber && exam.config.mockExamNumber !== 'dynamic'
                  ? `CFA Level I — Mock Exam ${exam.config.mockExamNumber}`
                  : exam.config.mode === 'session_1_only'
                  ? 'CFA Level I — Session 1 Only'
                  : exam.config.mode === 'session_2_only'
                  ? 'CFA Level I — Session 2 Only'
                  : 'CFA Level I Full Mock Exam';

                const s1Qs = exam.session1Questions || [];
                const s1Ans = exam.session1Answers || {};
                let s1Correct = 0;
                s1Qs.forEach(q => {
                  if (s1Ans[q.id] === q.correctAnswer) s1Correct++;
                });
                const s1Total = s1Qs.length;
                const s1Pct = s1Total > 0 ? Math.round((s1Correct / s1Total) * 1000) / 10 : 0;
                const isPass = s1Pct >= 70;

                const totalAns = Object.keys({ ...(exam.session1Answers || {}), ...(exam.session2Answers || {}) }).length;
                const totalQs = exam.config.questionCount || (exam.state === 'SESSION_1' ? (exam.session1Questions?.length || 90) : (exam.session2Questions?.length || 90));
                const totalMarked = Object.values({ ...(exam.session1Marked || {}), ...(exam.session2Marked || {}) }).filter(Boolean).length;

                const formatTime = (secs: number) => {
                  const h = Math.floor(secs / 3600);
                  const m = Math.floor((secs % 3600) / 60);
                  const s = secs % 60;
                  return `${h.toString().padStart(2, '0')}:${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
                };

                if (isBreak) {
                  return (
                    <div key={key} className="rounded-2xl border border-blue-300 bg-gradient-to-r from-blue-50 to-indigo-50/50 p-5 sm:p-6 shadow-xs text-slate-900">
                      <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-5">
                        <div className="space-y-2">
                          <div className="flex flex-wrap items-center gap-2">
                            <span className="inline-flex items-center space-x-1 rounded-md bg-emerald-100 px-2.5 py-0.5 text-xs font-bold text-emerald-800">
                              <CheckCircle2 className="w-3.5 h-3.5" />
                              <span>Session 1 Completed</span>
                            </span>
                            <span className="inline-flex items-center space-x-1 rounded-md bg-blue-100 px-2.5 py-0.5 text-xs font-bold text-blue-800">
                              <Coffee className="w-3.5 h-3.5" />
                              <span>Break in Progress (Flexible)</span>
                            </span>
                          </div>

                          <h3 className="text-lg sm:text-xl font-extrabold text-slate-900">
                            {title} — Ready for Session 2
                          </h3>

                          <div className="flex flex-wrap items-center gap-x-4 gap-y-1 text-xs text-slate-600">
                            <div>
                              Session 1 Score:{' '}
                              <strong className={`font-mono font-bold ${isPass ? 'text-emerald-700' : 'text-amber-700'}`}>
                                {s1Pct}% ({s1Correct}/{s1Total} Correct)
                              </strong>
                            </div>
                            <div>•</div>
                            <div className="font-medium text-slate-700">
                              Status:{' '}
                              <span className={isPass ? 'text-emerald-700 font-bold' : 'text-amber-700 font-bold'}>
                                {isPass ? 'Above 70% MPS Benchmark' : 'Below 70% MPS Benchmark'}
                              </span>
                            </div>
                            <div>•</div>
                            <div className="text-slate-500">
                              Session 2 Blueprint: 90 Questions • 135 Minutes
                            </div>
                          </div>

                          <p className="text-xs text-slate-500">
                            Your Session 1 answers and score are safely saved. Take Session 2 whenever you are ready.
                          </p>
                        </div>

                        <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2.5 shrink-0">
                          <button
                            onClick={() => handleDiscardExam(key, title)}
                            className="inline-flex items-center justify-center space-x-1.5 rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-100 transition-colors"
                          >
                            <RotateCcw className="w-3.5 h-3.5" />
                            <span>Reset / Discard</span>
                          </button>

                          {onViewAnalysis && (
                            <button
                              onClick={() => {
                                const matchingS1 = examHistory.find(h => h.id.startsWith(exam.id) || (h.config.mockExamNumber === exam.config.mockExamNumber && (h.config.mode === 'session_1_only' || h.id.endsWith('_s1'))));
                                if (matchingS1) {
                                  onViewAnalysis(matchingS1);
                                } else {
                                  const res = ScoringService.evaluateExam(
                                    exam.session1Questions || [],
                                    [],
                                    exam.session1Answers || {},
                                    {},
                                    exam.timing || {},
                                    exam.session1TimeSpentSec || 0,
                                    0
                                  );
                                  onViewAnalysis({
                                    id: `${exam.id}_s1`,
                                    name: `${title} (Session 1)`,
                                    createdAt: exam.session1StartedAt || Date.now(),
                                    completedAt: Date.now(),
                                    config: { ...exam.config, mode: 'session_1_only' },
                                    session1Questions: exam.session1Questions || [],
                                    session2Questions: [],
                                    session1Answers: exam.session1Answers || {},
                                    session2Answers: {},
                                    session1Marked: exam.session1Marked || {},
                                    session2Marked: {},
                                    timing: exam.timing || {},
                                    session1TimeSpentSec: exam.session1TimeSpentSec || 0,
                                    session2TimeSpentSec: 0,
                                    breakTimeSpentSec: 0,
                                    focusLostCount: exam.focusLostCount || 0,
                                    result: res
                                  });
                                }
                              }}
                              className="inline-flex items-center justify-center space-x-1.5 rounded-xl border border-emerald-300 bg-emerald-50 px-4 py-2.5 text-xs font-bold text-emerald-800 hover:bg-emerald-100 transition-colors shadow-2xs"
                              title="Analyze Session 1 Performance Report & Question Review"
                            >
                              <BarChart3 className="w-3.5 h-3.5 text-emerald-700" />
                              <span>Analyze Session 1</span>
                            </button>
                          )}

                          {onResumeExam && (
                            <button
                              onClick={() => onResumeExam(key)}
                              className="inline-flex items-center justify-center space-x-1.5 rounded-xl border border-blue-300 bg-white px-4 py-2.5 text-xs font-bold text-blue-700 hover:bg-blue-50 transition-colors"
                            >
                              <BookOpen className="w-3.5 h-3.5 text-blue-600" />
                              <span>Break Summary</span>
                            </button>
                          )}

                          <button
                            onClick={() => (onStartSession2Direct ? onStartSession2Direct(key) : onResumeExam && onResumeExam(key))}
                            className="inline-flex items-center justify-center space-x-2 rounded-xl bg-blue-600 px-5 py-2.5 text-xs font-bold text-white shadow-xs hover:bg-blue-700 transition-colors"
                          >
                            <Play className="w-3.5 h-3.5 fill-white" />
                            <span>Start Session 2 Mock</span>
                            <ArrowRight className="w-3.5 h-3.5" />
                          </button>
                        </div>
                      </div>
                    </div>
                  );
                }

                return (
                  <div key={key} className="rounded-2xl border border-amber-300 bg-gradient-to-r from-amber-50 to-orange-50/40 p-5 shadow-xs text-slate-900">
                    <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
                      <div className="space-y-1.5">
                        <div className="flex flex-wrap items-center gap-2">
                          <span className={`inline-flex items-center space-x-1 rounded-md px-2.5 py-0.5 text-xs font-bold ${
                            exam.isPaused ? 'bg-amber-100 text-amber-800 border border-amber-200' : 'bg-blue-100 text-blue-800 border border-blue-200'
                          }`}>
                            <span>{exam.isPaused ? 'Paused (Timer Frozen)' : 'In Progress'}</span>
                          </span>
                          <span className="rounded bg-slate-100 px-2 py-0.5 text-xs font-semibold text-slate-700 border border-slate-200">
                            {exam.config.mode === 'topic_mock' ? 'Topic Mock' : `Session ${exam.activeSession || 1}`}
                          </span>
                        </div>

                        <h3 className="text-base sm:text-lg font-bold text-slate-900">
                          {title}
                        </h3>

                        <div className="flex flex-wrap items-center gap-x-3 gap-y-1 text-xs text-slate-600">
                          <div className="flex items-center space-x-1">
                            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
                            <span>
                              {exam.state === 'SESSION_2' ? (
                                <>Session 2: <strong>{Object.keys(exam.session2Answers || {}).length}</strong> answered of {(exam.session2Questions?.length || 90)} ({totalAns}/{totalQs} overall)</>
                              ) : (
                                <><strong>{totalAns}</strong> answered of {totalQs} ({Math.round((totalAns / (totalQs || 1)) * 100)}%)</>
                              )}
                            </span>
                          </div>
                          <div>•</div>
                          <div>
                            <strong>{totalMarked}</strong> flagged for review
                          </div>
                          <div>•</div>
                          <div className="flex items-center space-x-1 text-amber-800 font-medium">
                            <Clock className="w-3.5 h-3.5 text-amber-600" />
                            <span>Frozen Remaining Time: <strong className="font-mono">{formatTime(exam.savedRemainingSec ?? 0)}</strong></span>
                          </div>
                        </div>

                        <p className="text-xs text-slate-500">
                          {exam.isPaused
                            ? 'Timer was completely frozen when paused. No elapsed time will ever be added.'
                            : 'Active session in progress.'}
                        </p>
                      </div>

                      <div className="flex items-center space-x-2.5 shrink-0">
                        <button
                          onClick={() => handleDiscardExam(key, title)}
                          className="inline-flex items-center justify-center space-x-1.5 rounded-xl border border-slate-300 bg-white px-3.5 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-100 transition-colors"
                        >
                          <RotateCcw className="w-3.5 h-3.5" />
                          <span>Reset / Discard</span>
                        </button>

                        {exam.state === 'SESSION_2' && onViewAnalysis && (
                          <button
                            onClick={() => {
                              const matchingS1 = examHistory.find(h => h.id.startsWith(exam.id) || (h.config.mockExamNumber === exam.config.mockExamNumber && (h.config.mode === 'session_1_only' || h.id.endsWith('_s1'))));
                              if (matchingS1) {
                                onViewAnalysis(matchingS1);
                              } else if (exam.session1Questions && exam.session1Questions.length > 0) {
                                const res = ScoringService.evaluateExam(
                                  exam.session1Questions,
                                  [],
                                  exam.session1Answers || {},
                                  {},
                                  exam.timing || {},
                                  exam.session1TimeSpentSec || 0,
                                  0
                                );
                                onViewAnalysis({
                                  id: `${exam.id}_s1`,
                                  name: `${title} (Session 1)`,
                                  createdAt: exam.session1StartedAt || Date.now(),
                                  completedAt: Date.now(),
                                  config: { ...exam.config, mode: 'session_1_only' },
                                  session1Questions: exam.session1Questions,
                                  session2Questions: [],
                                  session1Answers: exam.session1Answers || {},
                                  session2Answers: {},
                                  session1Marked: exam.session1Marked || {},
                                  session2Marked: {},
                                  timing: exam.timing || {},
                                  session1TimeSpentSec: exam.session1TimeSpentSec || 0,
                                  session2TimeSpentSec: 0,
                                  breakTimeSpentSec: 0,
                                  focusLostCount: exam.focusLostCount || 0,
                                  result: res
                                });
                              }
                            }}
                            className="inline-flex items-center justify-center space-x-1.5 rounded-xl border border-emerald-300 bg-emerald-50 px-3.5 py-2.5 text-xs font-bold text-emerald-800 hover:bg-emerald-100 transition-colors shadow-2xs"
                            title="Analyze Session 1 while Session 2 is paused"
                          >
                            <BarChart3 className="w-3.5 h-3.5 text-emerald-700" />
                            <span>Analyze S1</span>
                          </button>
                        )}

                        {onResumeExam && (
                          <button
                            onClick={() => onResumeExam(key)}
                            className="inline-flex items-center justify-center space-x-2 rounded-xl bg-blue-600 px-5 py-2.5 text-xs font-bold text-white shadow-xs hover:bg-blue-700 transition-colors"
                          >
                            <Play className="w-3.5 h-3.5 fill-white" />
                            <span>Resume Exam</span>
                          </button>
                        )}
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        )}

        {/* Collective Schweser Secret Sauce 93 LOS Weakness Diagnostic Card */}
        <div id="collective-weak-los-card" className="rounded-2xl border-2 border-indigo-200 bg-white p-6 shadow-sm transition-all">
          <div className="flex flex-col md:flex-row md:items-center justify-between border-b border-indigo-100 pb-4 mb-4 gap-3">
            <div>
              <div className="flex flex-wrap items-center gap-2">
                <span className="inline-flex items-center space-x-1.5 rounded-full bg-indigo-100 px-3 py-1 text-xs font-bold text-indigo-900 border border-indigo-300">
                  <Bookmark className="w-3.5 h-3.5 text-indigo-700" />
                  <span>Schweser Secret Sauce (2025) Curriculum Diagnostic</span>
                </span>
                <span className="inline-flex items-center space-x-1 rounded-full bg-blue-100 px-2.5 py-0.5 text-[10px] font-bold text-blue-800 border border-blue-200">
                  <Sparkles className="w-3 h-3 text-blue-600" />
                  <span>Collective CBT Intelligence</span>
                </span>
              </div>
              <h2 className="text-xl font-extrabold text-slate-900 mt-1.5 tracking-tight">
                Collective Weak LOS & Knowledge Gap Analysis (All Mocks)
              </h2>
              <p className="text-xs text-slate-500 mt-1 max-w-3xl leading-relaxed">
                Aggregated cross-mock analysis of all questions tested to date. The diagnostic engine maps every question to its exact lesson among the <strong>93 Schweser Secret Sauce modules</strong> across all 10 chapters, highlighting the specific LOS where mistakes occurred (&lt;70% accuracy) with direct study page links.
              </p>
            </div>

            <div className="flex items-center space-x-2 shrink-0">
              <a
                href="/Secret_Sauce_2025.pdf"
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center space-x-1.5 rounded-xl border border-indigo-200 bg-indigo-50 hover:bg-indigo-100 px-3.5 py-2 text-xs font-bold text-indigo-800 transition-colors shadow-2xs cursor-pointer"
                title="Open full 252-page Schweser Secret Sauce book"
              >
                <BookOpen className="w-3.5 h-3.5 text-indigo-600" />
                <span>Secret Sauce Book (252p)</span>
                <ExternalLink className="w-3 h-3 text-indigo-500" />
              </a>

              <button
                onClick={() => setIsCollectiveLOSExpanded(!isCollectiveLOSExpanded)}
                className="inline-flex items-center space-x-1 rounded-xl border border-slate-200 bg-white hover:bg-slate-100 px-3 py-2 text-xs font-semibold text-slate-700 transition-colors cursor-pointer"
              >
                <span>{isCollectiveLOSExpanded ? 'Collapse' : 'Expand Details'}</span>
                {isCollectiveLOSExpanded ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
              </button>
            </div>
          </div>

          {/* Mock Filter Pills & Selection Bar */}
          {collectiveLOS.availableMocks.length > 0 && (
            <div className="mb-4 rounded-xl border border-indigo-200 bg-indigo-50/40 p-3">
              <div className="flex flex-col md:flex-row md:items-center justify-between gap-2.5">
                <div className="flex items-center space-x-2">
                  <Filter className="w-3.5 h-3.5 text-indigo-700 shrink-0" />
                  <span className="text-xs font-bold text-slate-800">
                    Filter Mocks for LOS Analysis:
                  </span>
                  <span className="text-[11px] font-medium text-slate-500">
                    ({selectedMockFilterIds.length === 0 ? 'All Mocks' : `${selectedMockFilterIds.length} of ${collectiveLOS.availableMocks.length} Selected`})
                  </span>
                </div>

                <div className="flex flex-wrap items-center gap-1.5">
                  <button
                    onClick={() => setSelectedMockFilterIds([])}
                    className={`px-2.5 py-1 rounded-lg text-[11px] font-bold transition-all cursor-pointer ${
                      selectedMockFilterIds.length === 0
                        ? 'bg-indigo-600 text-white shadow-2xs'
                        : 'bg-white border border-slate-200 text-slate-700 hover:bg-slate-50'
                    }`}
                  >
                    All Mocks ({collectiveLOS.availableMocks.length})
                  </button>

                  {collectiveLOS.availableMocks.length > 1 && (
                    <button
                      onClick={() => {
                        if (collectiveLOS.availableMocks.length > 0) {
                          setSelectedMockFilterIds([collectiveLOS.availableMocks[0].id]);
                        }
                      }}
                      className={`px-2.5 py-1 rounded-lg text-[11px] font-bold transition-all cursor-pointer ${
                        selectedMockFilterIds.length === 1 && selectedMockFilterIds[0] === collectiveLOS.availableMocks[0]?.id
                          ? 'bg-indigo-600 text-white shadow-2xs'
                          : 'bg-white border border-slate-200 text-slate-700 hover:bg-slate-50'
                      }`}
                      title="Isolate analysis to only the most recent mock attempt"
                    >
                      Latest Mock Only ({collectiveLOS.availableMocks[0].name.replace('CFA Level I — ', '')})
                    </button>
                  )}
                </div>
              </div>

              {/* Individual Mock Checkbox Pills */}
              <div className="mt-2.5 flex flex-wrap gap-1.5">
                {collectiveLOS.availableMocks.map(m => {
                  const active = isMockActiveInFilter(m.id);
                  return (
                    <button
                      key={m.id}
                      onClick={() => handleToggleMockFilter(m.id)}
                      className={`inline-flex items-center space-x-1.5 rounded-lg px-2.5 py-1 text-xs font-medium transition-all border cursor-pointer ${
                        active
                          ? 'bg-white border-indigo-300 text-indigo-950 font-semibold shadow-2xs'
                          : 'bg-slate-100/80 border-slate-200 text-slate-400 line-through'
                      }`}
                    >
                      {active ? (
                        <CheckSquare className="w-3.5 h-3.5 text-indigo-600" />
                      ) : (
                        <Square className="w-3.5 h-3.5 text-slate-400" />
                      )}
                      <span>{m.name.replace('CFA Level I — ', '')}</span>
                      <span className="font-mono text-[10px] text-slate-500">
                        ({m.questionCount} Qs • {m.scorePercent}%)
                      </span>
                      {m.isLatest && (
                        <span className="ml-0.5 rounded bg-blue-100 text-blue-800 text-[9px] font-bold px-1.5 py-0.2">
                          Last Mock
                        </span>
                      )}
                    </button>
                  );
                })}
              </div>
            </div>
          )}

          {/* Aggregate KPI Summary Badges */}
          <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3 mb-5">
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-2.5 text-center">
              <div className="text-lg font-bold font-mono text-slate-800">{collectiveLOS.totalAttemptsAnalyzed}</div>
              <div className="text-[10px] font-semibold text-slate-500">Mocks Analyzed</div>
            </div>
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-2.5 text-center">
              <div className="text-lg font-bold font-mono text-slate-800">{collectiveLOS.totalQuestionsAnalyzed}</div>
              <div className="text-[10px] font-semibold text-slate-500">Questions Evaluated</div>
            </div>
            <div className="rounded-xl border border-indigo-200 bg-indigo-50/70 p-2.5 text-center">
              <div className="text-lg font-bold font-mono text-indigo-800">{collectiveLOS.totalDistinctLOSTested} of 93</div>
              <div className="text-[10px] font-semibold text-indigo-700">Distinct LOS Tested</div>
            </div>
            <div className="rounded-xl border border-rose-200 bg-rose-50/80 p-2.5 text-center">
              <div className="text-lg font-bold font-mono text-rose-700">{collectiveLOS.totalWeakLOSCount}</div>
              <div className="text-[10px] font-semibold text-rose-700">Weak Lessons (&lt;70%)</div>
            </div>
            <div className="rounded-xl border border-emerald-200 bg-emerald-50/80 p-2.5 text-center">
              <div className="text-lg font-bold font-mono text-emerald-700">{collectiveLOS.totalDistinctLOSTested - collectiveLOS.totalWeakLOSCount}</div>
              <div className="text-[10px] font-semibold text-emerald-700">Mastered Lessons</div>
            </div>
            <div className="rounded-xl border border-blue-200 bg-blue-50/80 p-2.5 text-center">
              <div className="text-lg font-bold font-mono text-blue-800">{collectiveOverallPct}%</div>
              <div className="text-[10px] font-semibold text-blue-700">Overall Accuracy</div>
            </div>
          </div>

          {/* Expandable Section */}
          {isCollectiveLOSExpanded && (
            <div className="space-y-4 pt-1">
              {/* Comparative Callout: What You Need to Do Better Compared to Your Last Mock */}
              {showCompareWithLastMock && collectiveLOS.comparisonAvailable && collectiveLOS.comparisonAreasToImprove.length > 0 && (
                <div className="rounded-xl border-2 border-amber-300 bg-gradient-to-r from-amber-50/80 via-rose-50/50 to-indigo-50/50 p-4 shadow-2xs">
                  <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-amber-200 pb-2.5 mb-3">
                    <div className="flex items-center space-x-2">
                      <div className="flex h-7 w-7 items-center justify-center rounded-lg bg-amber-500 text-white font-bold shadow-2xs">
                        <TrendingUp className="w-4 h-4" />
                      </div>
                      <div>
                        <h3 className="text-sm font-extrabold text-slate-900 tracking-tight flex items-center gap-1.5">
                          <span>What You Need to Do Better Compared to Your Last Mock</span>
                          {collectiveLOS.lastAttemptName && (
                            <span className="font-normal text-xs text-slate-600">
                              ({collectiveLOS.lastAttemptName.replace('CFA Level I — ', '')})
                            </span>
                          )}
                        </h3>
                        <p className="text-[11px] text-slate-600">
                          Priority Schweser Secret Sauce modules with errors in your latest exam, ranked by descending error rate with historical comparison.
                        </p>
                      </div>
                    </div>

                    <div className="flex items-center gap-1.5">
                      {collectiveLOS.persistentlyWeakCount > 0 && (
                        <span className="inline-flex items-center space-x-1 rounded-md bg-rose-100 border border-rose-300 px-2 py-0.5 text-[10px] font-bold text-rose-800">
                          <AlertTriangle className="w-3 h-3 text-rose-600" />
                          <span>{collectiveLOS.persistentlyWeakCount} Recurring Gaps</span>
                        </span>
                      )}
                      {collectiveLOS.newlyWeakCount > 0 && (
                        <span className="inline-flex items-center space-x-1 rounded-md bg-amber-100 border border-amber-300 px-2 py-0.5 text-[10px] font-bold text-amber-800">
                          <span>{collectiveLOS.newlyWeakCount} New Deficits</span>
                        </span>
                      )}
                      {collectiveLOS.improvedCount > 0 && (
                        <span className="inline-flex items-center space-x-1 rounded-md bg-emerald-100 border border-emerald-300 px-2 py-0.5 text-[10px] font-bold text-emerald-800">
                          <span>{collectiveLOS.improvedCount} Mastered</span>
                        </span>
                      )}
                      <button
                        onClick={() => setShowCompareWithLastMock(false)}
                        className="ml-1 rounded px-1.5 py-0.5 text-[10px] font-medium text-slate-500 hover:bg-amber-100 cursor-pointer"
                        title="Dismiss comparison banner"
                      >
                        Hide
                      </button>
                    </div>
                  </div>

                  {/* Priority Deficits from Last Mock Grid */}
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-2.5">
                    {collectiveLOS.comparisonAreasToImprove.slice(0, 8).map((item, idx) => (
                      <div
                        key={item.los.id}
                        className="rounded-lg border border-amber-200 bg-white/90 p-2.5 flex items-center justify-between gap-2 shadow-2xs hover:bg-white transition-all"
                      >
                        <div className="min-w-0 flex-1">
                          <div className="flex items-center space-x-1.5 mb-0.5">
                            <span className="font-mono text-[10px] font-bold px-1.5 py-0.2 rounded bg-amber-100 text-amber-900 border border-amber-200">
                              #{idx + 1} {item.los.id}
                            </span>
                            <span className="text-[9px] font-semibold text-slate-600 bg-slate-100 px-1.5 py-0.2 rounded border border-slate-200 truncate">
                              {item.los.topic}
                            </span>
                            <span className={`text-[9px] font-bold px-1.5 py-0.2 rounded-full border ${
                              item.comparisonStatus === 'persistently_weak'
                                ? 'bg-rose-100 text-rose-800 border-rose-300'
                                : 'bg-amber-100 text-amber-800 border-amber-300'
                            }`}>
                              {item.comparisonStatus === 'persistently_weak' ? 'Recurring Gap' : 'New Deficit in Last Mock'}
                            </span>
                          </div>

                          <h4 className="text-xs font-bold text-slate-900 truncate" title={item.los.title}>
                            {item.los.title}
                          </h4>

                          <div className="text-[10px] text-slate-600 mt-0.5 flex flex-wrap items-center gap-x-2">
                            <span>
                              Last Mock:{' '}
                              <strong className="text-rose-700 font-mono">
                                {item.lastMockErrorPercent ?? 100}% Error Rate ({item.lastMockIncorrect ?? item.incorrect}/{item.lastMockTotal ?? item.total} missed)
                              </strong>
                            </span>
                            {item.priorMocksScorePercent !== undefined && (
                              <span>
                                Prior: <strong className="font-mono">{item.priorMocksScorePercent}%</strong>
                              </span>
                            )}
                          </div>
                        </div>

                        <a
                          href={`/Secret_Sauce_2025.pdf#page=${item.los.page}`}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center space-x-1 rounded-md border border-indigo-300 bg-indigo-50 hover:bg-indigo-100 px-2 py-1 text-[10px] font-bold text-indigo-800 transition-colors shrink-0 shadow-2xs cursor-pointer"
                          title={`Study ${item.los.title} at page ${item.los.page} in Secret Sauce`}
                        >
                          <BookOpen className="w-3 h-3 text-indigo-600" />
                          <span>Study p.{item.los.page}</span>
                          <ExternalLink className="w-2.5 h-2.5 text-indigo-400" />
                        </a>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {!showCompareWithLastMock && collectiveLOS.comparisonAvailable && collectiveLOS.comparisonAreasToImprove.length > 0 && (
                <div className="flex justify-end">
                  <button
                    onClick={() => setShowCompareWithLastMock(true)}
                    className="inline-flex items-center space-x-1.5 text-xs font-semibold text-amber-900 bg-amber-50 hover:bg-amber-100 border border-amber-300 rounded-lg px-3 py-1 cursor-pointer transition-colors shadow-2xs"
                  >
                    <TrendingUp className="w-3.5 h-3.5 text-amber-600" />
                    <span>Show &quot;What to Do Better Compared to Last Mock&quot; Deficit Analysis</span>
                  </button>
                </div>
              )}

              {/* Controls: Tabs, Limit Pills, Min Questions, Topic Filter, Search */}
              <div className="space-y-2 p-2.5 bg-slate-50 rounded-xl border border-slate-200">
                <div className="flex flex-col md:flex-row md:items-center justify-between gap-2.5">
                  <div className="flex items-center space-x-1.5">
                    <button
                      onClick={() => setCollectiveLOSFilterTab('WEAK')}
                      className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                        collectiveLOSFilterTab === 'WEAK'
                          ? 'bg-rose-600 text-white shadow-xs'
                          : 'text-slate-600 hover:bg-white hover:text-slate-900'
                      }`}
                    >
                      High-Priority Weak Lessons ({collectiveLOS.totalWeakLOSCount})
                    </button>
                    <button
                      onClick={() => setCollectiveLOSFilterTab('ALL')}
                      className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                        collectiveLOSFilterTab === 'ALL'
                          ? 'bg-blue-600 text-white shadow-xs'
                          : 'text-slate-600 hover:bg-white hover:text-slate-900'
                      }`}
                    >
                      All Tested Lessons ({collectiveLOS.totalDistinctLOSTested})
                    </button>
                  </div>

                  {/* List limit selector: Top 15 / Top 25 / All (Prompt requirement) */}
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
                      All ({displayedCollectiveLOS.length})
                    </button>
                  </div>
                </div>

                <div className="flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-2 pt-1 border-t border-slate-200/80">
                  <div className="flex flex-wrap items-center gap-2">
                    {/* Sample size threshold filter */}
                    <div className="flex items-center space-x-1">
                      <span className="text-[11px] font-medium text-slate-500">Sample Size:</span>
                      <select
                        value={minQuestionsThreshold}
                        onChange={(e) => setMinQuestionsThreshold(Number(e.target.value))}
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
                      value={collectiveLOSTopicFilter}
                      onChange={(e) => setCollectiveLOSTopicFilter(e.target.value)}
                      className="rounded-lg border border-slate-300 bg-white px-2 py-1 text-xs font-medium text-slate-700 focus:border-blue-500 focus:outline-none"
                    >
                      <option value="ALL">All 10 CFA Topics</option>
                      {Object.keys(collectiveLOS.byTopic).map(topic => {
                        const topicData = collectiveLOS.byTopic[topic as CFATopic];
                        return (
                          <option key={topic} value={topic}>
                            {topic} ({topicData?.weakLOS?.length || 0} weak / {topicData?.allLOS?.length || 0} tested)
                          </option>
                        );
                      })}
                    </select>
                  </div>

                  <div className="relative">
                    <Search className="w-3.5 h-3.5 text-slate-400 absolute left-2.5 top-1/2 -translate-y-1/2" />
                    <input
                      type="text"
                      placeholder="Search lesson or code..."
                      value={collectiveLOSSearchQuery}
                      onChange={(e) => setCollectiveLOSSearchQuery(e.target.value)}
                      className="w-full sm:w-48 rounded-lg border border-slate-300 bg-white pl-8 pr-3 py-1 text-xs text-slate-900 placeholder-slate-400 focus:border-blue-500 focus:outline-none"
                    />
                  </div>
                </div>
              </div>

              {/* Lesson Cards List Arranged in Strictly Descending Order of Highest Error Ratio */}
              {displayedCollectiveLOS.length === 0 ? (
                <div className="rounded-xl border border-emerald-200 bg-emerald-50/70 p-6 text-center text-xs text-emerald-800 font-medium">
                  <CheckCircle2 className="w-6 h-6 text-emerald-600 mx-auto mb-1.5" />
                  <span>
                    {collectiveLOSFilterTab === 'WEAK'
                      ? 'No weak lessons found under the selected filters! All evaluated lessons achieved ≥70% score.'
                      : 'No lessons matched your search query or sample size filter.'}
                  </span>
                </div>
              ) : (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-3 max-h-[540px] overflow-y-auto pr-1">
                  {displayedCollectiveLOS.map((item, index) => (
                    <div
                      key={item.los.id}
                      className={`rounded-xl border p-3.5 flex flex-col justify-between transition-all ${
                        item.isWeak
                          ? 'border-rose-200 bg-rose-50/30 hover:bg-rose-50/60'
                          : 'border-slate-200 bg-white hover:bg-slate-50/60'
                      }`}
                    >
                      <div>
                        <div className="flex items-center justify-between mb-1.5">
                          <div className="flex items-center space-x-1.5">
                            {/* Explicit Rank Number */}
                            <span className="font-mono text-[10px] font-bold px-1.5 py-0.5 rounded bg-slate-900 text-white shadow-2xs">
                              #{index + 1}
                            </span>
                            <span className="font-mono text-[11px] font-bold px-2 py-0.5 rounded bg-indigo-100 text-indigo-900 border border-indigo-200">
                              {item.los.id}
                            </span>
                            <span className="text-[10px] font-semibold text-slate-600 bg-slate-100 px-2 py-0.5 rounded border border-slate-200">
                              {item.los.topic}
                            </span>
                          </div>

                          {/* Highest Ratio of Incorrect Answers Badge */}
                          <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full border ${
                            item.errorPercent >= 70
                              ? 'bg-rose-100 text-rose-800 border-rose-300'
                              : item.errorPercent > 30
                              ? 'bg-amber-100 text-amber-800 border-amber-300'
                              : 'bg-emerald-100 text-emerald-800 border-emerald-300'
                          }`}>
                            {item.errorPercent}% Error Rate
                          </span>
                        </div>

                        <h4 className="text-xs font-bold text-slate-900 leading-snug line-clamp-1">
                          {item.los.title}
                        </h4>

                        <div className="text-[10px] text-slate-500 mt-1 flex flex-wrap items-center gap-x-1.5">
                          <span>{item.los.chapter}</span>
                          <span>•</span>
                          <span className="font-semibold text-indigo-700">Secret Sauce p. {item.los.page}</span>
                          {item.comparisonStatus && item.comparisonStatus !== 'steady' && (
                            <>
                              <span>•</span>
                              <span className={`font-semibold ${
                                item.comparisonStatus === 'persistently_weak'
                                  ? 'text-rose-700'
                                  : item.comparisonStatus === 'newly_weak'
                                  ? 'text-amber-700'
                                  : 'text-emerald-700'
                              }`}>
                                {item.comparisonStatus === 'persistently_weak'
                                  ? 'Recurring Gap'
                                  : item.comparisonStatus === 'newly_weak'
                                  ? 'New Deficit in Last Mock'
                                  : 'Improved'}
                              </span>
                            </>
                          )}
                        </div>
                      </div>

                      <div className="mt-3 pt-2.5 border-t border-slate-100 flex items-center justify-between gap-2">
                        <div className="space-y-1">
                          <div className="text-[11px] font-mono text-slate-600">
                            <strong>{item.correct}</strong> of <strong>{item.total}</strong> Correct{' '}
                            <span className={item.scorePercent >= 70 ? 'text-emerald-700 font-bold' : 'text-rose-700 font-bold'}>
                              ({item.scorePercent}%)
                            </span>
                            <span className="text-[10px] text-rose-600 ml-1">
                              ({item.incorrect} incorrect)
                            </span>
                          </div>
                          <div className="h-1.5 w-24 bg-slate-200 rounded-full overflow-hidden">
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

                        <a
                          href={`/Secret_Sauce_2025.pdf#page=${item.los.page}`}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="inline-flex items-center space-x-1 rounded-lg border border-indigo-300 bg-indigo-50 hover:bg-indigo-100 px-2.5 py-1.5 text-[11px] font-bold text-indigo-800 transition-colors shadow-2xs shrink-0 cursor-pointer"
                          title={`Study ${item.los.title} in Schweser Secret Sauce book at page ${item.los.page}`}
                        >
                          <BookOpen className="w-3 h-3 text-indigo-600" />
                          <span>Study p. {item.los.page}</span>
                          <ExternalLink className="w-2.5 h-2.5 text-indigo-400" />
                        </a>
                      </div>
                    </div>
                  ))}
                </div>
              )}

              {/* Topic Weakness Overview Grid (Prompt: By Broad Topic) */}
              <div className="mt-5 pt-4 border-t border-slate-200">
                <div className="flex items-center justify-between mb-3">
                  <h3 className="text-xs font-bold uppercase tracking-wider text-slate-700 flex items-center space-x-1.5">
                    <BarChart3 className="w-3.5 h-3.5 text-blue-600" />
                    <span>Topic-by-Topic Curriculum Health & Weakness Summary</span>
                  </h3>
                  <span className="text-[10px] text-slate-400">All 10 CFA Topics</span>
                </div>

                <div className="grid grid-cols-2 sm:grid-cols-5 gap-2.5">
                  {Object.entries(collectiveLOS.byTopic).map(([topicName, summary]) => {
                    const isPassed = summary.scorePercent >= 70;
                    return (
                      <div
                        key={topicName}
                        onClick={() => {
                          setCollectiveLOSTopicFilter(topicName);
                          setCollectiveLOSFilterTab('WEAK');
                        }}
                        className={`rounded-xl border p-2.5 text-left cursor-pointer transition-all ${
                          summary.totalQuestions === 0
                            ? 'border-slate-200 bg-slate-50/50 opacity-60'
                            : summary.weakLOS.length > 0
                            ? 'border-rose-200 bg-rose-50/40 hover:border-rose-300 hover:shadow-2xs'
                            : 'border-emerald-200 bg-emerald-50/40 hover:border-emerald-300 hover:shadow-2xs'
                        }`}
                      >
                        <div className="text-[11px] font-bold text-slate-900 truncate" title={topicName}>
                          {topicName}
                        </div>
                        <div className="flex items-center justify-between mt-1 text-[10px] font-mono">
                          <span className="text-slate-500">{summary.totalQuestions} Qs</span>
                          <span className={isPassed ? 'text-emerald-700 font-bold' : 'text-rose-700 font-bold'}>
                            {summary.totalQuestions > 0 ? `${summary.scorePercent}%` : 'N/A'}
                          </span>
                        </div>
                        <div className="mt-1 text-[10px] font-medium text-slate-600">
                          {summary.weakLOS.length > 0 ? (
                            <span className="text-rose-700 font-bold">{summary.weakLOS.length} Weak Lessons</span>
                          ) : summary.totalQuestions > 0 ? (
                            <span className="text-emerald-700 font-semibold">All Strong</span>
                          ) : (
                            <span className="text-slate-400">Untested</span>
                          )}
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Rapid Practice & Learn Quiz Feature Banner */}
        <div className="relative overflow-hidden rounded-2xl border border-amber-300 bg-gradient-to-r from-amber-50 via-orange-50/70 to-yellow-50/50 p-6 sm:p-7 shadow-xs">
          <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
            <div className="space-y-2 max-w-2xl">
              <div className="flex flex-wrap items-center gap-2">
                <span className="inline-flex items-center space-x-1.5 rounded-full bg-amber-100 border border-amber-300 px-3 py-0.5 text-xs font-bold text-amber-900">
                  <Zap className="w-3.5 h-3.5 fill-amber-600 text-amber-600" />
                  <span>Instant Reveal & Learn Mode</span>
                </span>
                <span className="rounded-full bg-slate-900 text-white text-[11px] font-mono px-2.5 py-0.5">
                  2,810 Question Master Bank
                </span>
              </div>
              <h2 className="text-xl sm:text-2xl font-black text-slate-900 tracking-tight">
                Rapid Practice & Learn Quiz
              </h2>
              <p className="text-xs sm:text-sm text-slate-700 leading-relaxed">
                Generate a custom quiz for any number of input questions $N$ from the master question bank. The answer and full CFA step-by-step solution are revealed immediately when you click an option so you can practice and learn on the fly.
              </p>

              {/* Live Bank Progress Metrics */}
              <div className="flex flex-wrap items-center gap-2 pt-1 font-mono text-xs">
                <span className="inline-flex items-center space-x-1 rounded-md bg-amber-100/90 text-amber-900 border border-amber-300 px-2.5 py-1 font-bold">
                  <span>{bankStats.totalAttempted.toLocaleString()} / 2,810 Attempted</span>
                  <span className="text-[10px] text-amber-700">({Math.round((bankStats.totalAttempted / (bankStats.totalQuestions || 1)) * 100)}%)</span>
                </span>
                <span className="inline-flex items-center space-x-1 rounded-md bg-emerald-100/90 text-emerald-900 border border-emerald-300 px-2.5 py-1 font-bold">
                  <span>{bankStats.totalCorrect.toLocaleString()} Right</span>
                  {bankStats.totalAttempted > 0 && <span className="text-[10px] text-emerald-700">({bankStats.overallAccuracyPct}%)</span>}
                </span>
                <span className="inline-flex items-center space-x-1 rounded-md bg-rose-100/90 text-rose-900 border border-rose-300 px-2.5 py-1 font-bold">
                  <span>{bankStats.totalIncorrect.toLocaleString()} Wrong</span>
                </span>
                <span className="inline-flex items-center space-x-1 rounded-md bg-blue-100/90 text-blue-900 border border-blue-300 px-2.5 py-1 font-bold">
                  <span>{bankStats.totalUnattempted.toLocaleString()} Fresh Qs</span>
                </span>
              </div>
            </div>

            <div className="flex flex-wrap sm:flex-nowrap lg:flex-col items-stretch sm:items-center lg:items-end gap-2.5 shrink-0">
              <div className="flex items-center gap-2">
                <button
                  onClick={() => onOpenPracticeQuiz(10)}
                  className="px-3.5 py-2 rounded-xl bg-white border border-amber-300 hover:bg-amber-100/70 text-slate-800 text-xs font-bold font-mono transition-colors shadow-2xs cursor-pointer"
                  title="Launch instant 10-question quiz"
                >
                  Quick 10 Qs
                </button>
                <button
                  onClick={() => onOpenPracticeQuiz(25)}
                  className="px-3.5 py-2 rounded-xl bg-white border border-amber-300 hover:bg-amber-100/70 text-slate-800 text-xs font-bold font-mono transition-colors shadow-2xs cursor-pointer"
                  title="Launch instant 25-question quiz"
                >
                  Quick 25 Qs
                </button>
                <button
                  onClick={() => onOpenPracticeQuiz(50)}
                  className="px-3.5 py-2 rounded-xl bg-white border border-amber-300 hover:bg-amber-100/70 text-slate-800 text-xs font-bold font-mono transition-colors shadow-2xs cursor-pointer"
                  title="Launch instant 50-question quiz"
                >
                  Quick 50 Qs
                </button>
              </div>

              <div className="flex flex-col sm:flex-row lg:flex-col gap-2 w-full sm:w-auto">
                <button
                  onClick={() => onOpenPracticeQuiz()}
                  className="inline-flex items-center justify-center space-x-2 rounded-xl bg-gradient-to-r from-amber-600 to-orange-600 hover:from-amber-500 hover:to-orange-500 text-white px-5 py-2.5 text-xs font-black shadow-sm transition-all hover:scale-[1.02] active:scale-[0.98] cursor-pointer"
                >
                  <Zap className="w-4 h-4 fill-white" />
                  <span>Custom Quiz ($N$ Questions)...</span>
                  <ArrowRight className="w-3.5 h-3.5" />
                </button>

                {bankStats.totalAttempted > 0 && (
                  <button
                    onClick={() => onOpenPracticeQuiz(undefined, undefined, 'REVISION')}
                    className="inline-flex items-center justify-center space-x-1.5 rounded-xl border border-blue-400/80 bg-blue-900/90 hover:bg-blue-800 text-white px-4 py-2 text-xs font-bold transition-all shadow-2xs cursor-pointer"
                    title="Visit each attempted question linearly in sequence to revise"
                  >
                    <BookOpen className="w-3.5 h-3.5 text-blue-200" />
                    <span>Linear Revision ({bankStats.totalAttempted} Qs)</span>
                  </button>
                )}
              </div>
            </div>
          </div>
        </div>

        {/* Hero Card */}
        <div className="rounded-2xl border border-slate-300 bg-white p-6 shadow-sm md:p-8">
          <div className="text-center max-w-3xl mx-auto">
            <span className="inline-flex items-center rounded-full bg-blue-50 px-3.5 py-1 text-xs font-bold text-blue-700 border border-blue-200 mb-3">
              Official 2026 CFA Institute Curriculum Standard • 10 Full Mock Papers • 2,810+ Authentic Question Bank
            </span>
            <h1 className="text-2xl font-extrabold tracking-tight text-slate-900 sm:text-3xl">
              CFA Level I (2026) Mock Exam Suite
            </h1>
            <p className="mt-2 text-xs sm:text-sm text-slate-600 leading-relaxed">
              Select from <strong>10 distinct full 180-question mock exams</strong> (1,800 unique questions, zero repeats across mocks) or practice from our 2,810+ authentic curriculum and premium practice question bank. All mocks strictly follow the official 2-session computer-based testing format with authoritative timing, BA II Plus financial calculator, and deep diagnostic analytics.
            </p>
          </div>

          {/* Distinct Mock Exams Selection Grid (With Thumbnail Accuracy & Completion Badges) */}
          <div className="my-8 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {mockOptions.map(mock => {
              const isSelected = selectedMockNum === mock.id;
              const historyInfo = getMockHistoryInfo(mock.id);
              const activeExam = getMockActiveInfo(mock.id);
              const hasActiveExam = !!activeExam;
              const isFullCompleted = !!historyInfo?.isFullMock;
              const isS1Completed = !!historyInfo?.isS1Only || (hasActiveExam && activeExam.state === 'BREAK') || (hasActiveExam && activeExam.state === 'SESSION_2');
              const isAttempted = isFullCompleted || isS1Completed;

              // Calculate in-flight S1 metrics if in break or S2
              let activeS1Pct = 0;
              let activeS1Correct = 0;
              let activeS1Total = 0;
              if (hasActiveExam && (activeExam.state === 'BREAK' || activeExam.state === 'SESSION_2')) {
                const s1Qs = activeExam.session1Questions || [];
                const s1Ans = activeExam.session1Answers || {};
                activeS1Total = s1Qs.length;
                s1Qs.forEach(q => {
                  if (s1Ans[q.id] === q.correctAnswer) activeS1Correct++;
                });
                activeS1Pct = activeS1Total > 0 ? Math.round((activeS1Correct / activeS1Total) * 1000) / 10 : 0;
              }

              return (
                <div
                  key={mock.id}
                  onClick={() => setSelectedMockNum(mock.id)}
                  className={`group relative flex flex-col justify-between rounded-2xl border p-5 cursor-pointer transition-all ${
                    isSelected
                      ? 'border-blue-600 bg-blue-50/50 ring-2 ring-blue-600 shadow-md'
                      : isFullCompleted
                      ? 'border-emerald-300 bg-emerald-50/20 hover:border-emerald-400 hover:shadow-xs'
                      : isS1Completed
                      ? 'border-blue-300 bg-blue-50/20 hover:border-blue-400 hover:shadow-xs'
                      : 'border-slate-200 bg-white hover:border-slate-300 hover:shadow-xs'
                  }`}
                >
                  <div>
                    {/* Header with Title and Badges */}
                    <div className="flex items-center justify-between mb-2">
                      <span className="text-sm font-bold text-slate-900 font-mono flex items-center space-x-1.5">
                        <span>{mock.title}</span>
                      </span>
                      <div className="flex items-center space-x-1.5">
                        {isFullCompleted && (
                          <span className="flex items-center space-x-1 rounded-full bg-emerald-100 px-2 py-0.5 text-[10px] font-bold text-emerald-800 border border-emerald-300">
                            <CheckCircle2 className="w-3 h-3 text-emerald-600" />
                            <span>Both Sessions Done</span>
                          </span>
                        )}
                        {!isFullCompleted && hasActiveExam && activeExam.state === 'SESSION_2' && (
                          <span className="flex items-center space-x-1 rounded-full bg-amber-100 px-2 py-0.5 text-[10px] font-bold text-amber-800 border border-amber-300">
                            <span>S2 in Progress ({Object.keys(activeExam.session2Answers || {}).length}/90)</span>
                          </span>
                        )}
                        {!isFullCompleted && hasActiveExam && activeExam.state === 'BREAK' && (
                          <span className="flex items-center space-x-1 rounded-full bg-blue-100 px-2 py-0.5 text-[10px] font-bold text-blue-800 border border-blue-300">
                            <CheckCircle2 className="w-3 h-3 text-emerald-600" />
                            <span>S1 Done • Ready for S2</span>
                          </span>
                        )}
                        {!isFullCompleted && !hasActiveExam && historyInfo?.isS1Only && (
                          <span className="flex items-center space-x-1 rounded-full bg-emerald-100 px-2 py-0.5 text-[10px] font-bold text-emerald-800 border border-emerald-300">
                            <CheckCircle2 className="w-3 h-3 text-emerald-600" />
                            <span>Session 1 Done</span>
                          </span>
                        )}
                        {!isFullCompleted && hasActiveExam && activeExam.state === 'SESSION_1' && (
                          <span className="flex items-center space-x-1 rounded-full bg-amber-100 px-2 py-0.5 text-[10px] font-bold text-amber-800 border border-amber-300">
                            <span>S1 in Progress ({Object.keys(activeExam.session1Answers || {}).length}/90)</span>
                          </span>
                        )}
                        {mock.badge && !isAttempted && !hasActiveExam && (
                          <span className="rounded bg-blue-100 px-2 py-0.5 text-[10px] font-bold text-blue-700">
                            {mock.badge}
                          </span>
                        )}
                      </div>
                    </div>

                    <div className="text-xs font-semibold text-blue-600 mb-1">
                      {mock.subtitle}
                    </div>
                    <p className="text-xs text-slate-500 leading-relaxed mb-3">
                      {mock.desc}
                    </p>

                    {/* Historical / Active Thumbnail Accuracy Banner */}
                    {historyInfo && (
                      <div className="rounded-xl border border-emerald-200 bg-emerald-50/80 p-2.5 mb-3 space-y-1.5">
                        <div className="flex items-center justify-between text-xs">
                          <span className="font-semibold text-emerald-950 flex items-center space-x-1">
                            <Award className="w-3.5 h-3.5 text-emerald-600" />
                            <span>{historyInfo.isFullMock ? 'Collective Score:' : 'Session 1 Score:'}</span>
                          </span>
                          <span className="font-bold font-mono text-emerald-800">
                            {historyInfo.latestAccuracy}% ({historyInfo.correct}/{historyInfo.total})
                          </span>
                        </div>
                        {/* Visual Progress Bar */}
                        <div className="h-1.5 w-full bg-emerald-200 rounded-full overflow-hidden">
                          <div
                            className={`h-full transition-all rounded-full ${
                              historyInfo.latestAccuracy >= 70 ? 'bg-emerald-600' : 'bg-amber-500'
                            }`}
                            style={{ width: `${Math.min(100, Math.max(5, historyInfo.latestAccuracy))}%` }}
                          />
                        </div>
                        <div className="flex items-center justify-between text-[10px] text-emerald-800">
                          <span>Best: {historyInfo.bestAccuracy}%</span>
                          <span>Completed on {historyInfo.date}</span>
                        </div>
                      </div>
                    )}

                    {!historyInfo && hasActiveExam && (activeExam.state === 'BREAK' || activeExam.state === 'SESSION_2') && activeS1Total > 0 && (
                      <div className="rounded-xl border border-blue-200 bg-blue-50/80 p-2.5 mb-3 space-y-1.5">
                        <div className="flex items-center justify-between text-xs">
                          <span className="font-semibold text-blue-950 flex items-center space-x-1">
                            <Award className="w-3.5 h-3.5 text-blue-600" />
                            <span>Session 1 Score:</span>
                          </span>
                          <span className="font-bold font-mono text-blue-800">
                            {activeS1Pct}% ({activeS1Correct}/{activeS1Total})
                          </span>
                        </div>
                        <div className="h-1.5 w-full bg-blue-200 rounded-full overflow-hidden">
                          <div
                            className={`h-full transition-all rounded-full ${
                              activeS1Pct >= 70 ? 'bg-emerald-600' : 'bg-amber-500'
                            }`}
                            style={{ width: `${Math.min(100, Math.max(5, activeS1Pct))}%` }}
                          />
                        </div>
                        <div className="flex items-center justify-between text-[10px] text-blue-800">
                          <span>Session 1 Verified</span>
                          <span>Ready for Session 2</span>
                        </div>
                      </div>
                    )}
                  </div>

                  {/* Card Actions Footer */}
                  <div className="mt-2 pt-3 border-t border-slate-100 flex flex-col gap-2">
                    <div className="flex items-center justify-between text-[11px] font-mono text-slate-500">
                      <span>
                        {hasActiveExam && activeExam.state === 'SESSION_2'
                          ? `S2: ${Object.keys(activeExam.session2Answers || {}).length}/90 Ans`
                          : isFullCompleted
                          ? '180 Qs • Both Sessions'
                          : isS1Completed
                          ? 'S1 Done • S2 Available'
                          : '180 Qs • 2 Sessions'}
                      </span>
                      {historyInfo && (
                        <span className="text-emerald-700 font-semibold font-sans">
                          {isFullCompleted ? 'Collective 180 Qs' : 'S1 (77% MPS)'}
                        </span>
                      )}
                    </div>

                    <div className="flex flex-wrap items-center gap-1.5 justify-end">
                      {/* 1. ANALYZE EXAM BUTTON: Always present if an attempt exists! */}
                      {historyInfo && onViewAnalysis && (
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            onViewAnalysis(historyInfo.fullMockAttempt || historyInfo.attempt);
                          }}
                          className="flex items-center space-x-1 rounded-lg border border-blue-300 bg-blue-50/80 px-2.5 py-1.5 text-xs font-bold text-blue-700 hover:bg-blue-100 hover:text-blue-900 transition-colors shadow-2xs"
                          title={isFullCompleted ? 'View Collective Analysis of Both Sessions' : 'Analyze Session 1 Exam'}
                        >
                          <BarChart3 className="w-3.5 h-3.5 text-blue-600" />
                          <span>{isFullCompleted ? 'Collective Analysis' : 'Analyze S1'}</span>
                        </button>
                      )}

                      {/* 2. START / RESUME SESSION 2 BUTTON: Direct option to give Session 2 of the mock! */}
                      {hasActiveExam && activeExam.state === 'BREAK' && (
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            if (onStartSession2Direct) {
                              onStartSession2Direct(activeExam.examKey || activeExam.id);
                            } else if (onResumeExam) {
                              onResumeExam(activeExam.examKey || activeExam.id);
                            }
                          }}
                          className="flex items-center space-x-1 rounded-lg bg-blue-600 hover:bg-blue-700 px-3 py-1.5 text-xs font-bold text-white transition-colors shadow-2xs"
                          title="Start Session 2 of this mock exam"
                        >
                          <Play className="w-3 h-3 fill-white" />
                          <span>Start Session 2</span>
                        </button>
                      )}

                      {hasActiveExam && activeExam.state === 'SESSION_2' && (
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            if (onResumeExam) onResumeExam(activeExam.examKey || activeExam.id);
                          }}
                          className="flex items-center space-x-1 rounded-lg bg-amber-600 hover:bg-amber-700 px-3 py-1.5 text-xs font-bold text-white transition-colors shadow-2xs"
                          title="Resume paused Session 2"
                        >
                          <Play className="w-3 h-3 fill-white" />
                          <span>Resume S2</span>
                        </button>
                      )}

                      {hasActiveExam && activeExam.state === 'SESSION_1' && (
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            if (onResumeExam) onResumeExam(activeExam.examKey || activeExam.id);
                          }}
                          className="flex items-center space-x-1 rounded-lg bg-blue-600 hover:bg-blue-700 px-3 py-1.5 text-xs font-bold text-white transition-colors shadow-2xs"
                          title="Resume paused Session 1"
                        >
                          <Play className="w-3 h-3 fill-white" />
                          <span>Resume S1</span>
                        </button>
                      )}

                      {!hasActiveExam && historyInfo?.isS1Only && (
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            if (onStartSession2Direct) {
                              onStartSession2Direct(mock.id.toString());
                            } else {
                              handleLaunchMock('session_2_only', mock.id);
                            }
                          }}
                          className="flex items-center space-x-1 rounded-lg bg-blue-600 hover:bg-blue-700 px-3 py-1.5 text-xs font-bold text-white transition-colors shadow-2xs"
                          title="Give Session 2 of this mock exam"
                        >
                          <Play className="w-3 h-3 fill-white" />
                          <span>Start Session 2</span>
                        </button>
                      )}

                      {/* 3. START / RETAKE MOCK BUTTON */}
                      {(!hasActiveExam && !historyInfo?.isS1Only) && (
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            handleLaunchMock('full_mock', mock.id);
                          }}
                          className={`flex items-center space-x-1 rounded-lg px-3 py-1.5 text-xs font-bold text-white transition-colors shadow-2xs ${
                            isFullCompleted
                              ? 'bg-slate-700 hover:bg-slate-800'
                              : 'bg-blue-600 hover:bg-blue-700'
                          }`}
                          title={isFullCompleted ? 'Retake Full Mock Exam from Session 1' : 'Start Full Mock Exam'}
                        >
                          {isFullCompleted ? <RotateCcw className="w-3 h-3" /> : <Play className="w-3 h-3 fill-white" />}
                          <span>{isFullCompleted ? 'Retake' : 'Start Mock'}</span>
                        </button>
                      )}

                      {/* Secondary Retake Option for in-progress or S1-only states */}
                      {(hasActiveExam || historyInfo?.isS1Only) && (
                        <button
                          onClick={(e) => {
                            e.stopPropagation();
                            if (window.confirm(`Start a fresh retake of Mock ${mock.id}? Any active Session 1 or 2 progress for this mock will be reset.`)) {
                              if (hasActiveExam) {
                                StorageService.removeActiveExam(activeExam.examKey || activeExam.id);
                                setActiveExams(StorageService.getAllActiveExams());
                              }
                              handleLaunchMock('full_mock', mock.id);
                            }
                          }}
                          className="flex items-center space-x-1 rounded-lg border border-slate-200 bg-white hover:bg-slate-100 px-2 py-1.5 text-xs font-medium text-slate-600 transition-colors shadow-2xs"
                          title="Start fresh retake from Session 1"
                        >
                          <RotateCcw className="w-3 h-3 text-slate-500" />
                          <span className="hidden sm:inline">Retake</span>
                        </button>
                      )}
                    </div>
                  </div>
                </div>
              );
            })}
          </div>

          {/* Quick Specification Badges (Prompt #8) */}
          <div className="my-6 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6 max-w-4xl mx-auto">
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-2.5 text-center">
              <div className="text-base font-bold font-mono text-slate-900">720 Qs</div>
              <div className="text-[10px] font-medium text-slate-500">4 Full Mock Banks</div>
            </div>
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-2.5 text-center">
              <div className="text-base font-bold font-mono text-slate-900">2 Sessions</div>
              <div className="text-[10px] font-medium text-slate-500">90 Qs / Session</div>
            </div>
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-2.5 text-center">
              <div className="text-base font-bold font-mono text-slate-900">135 Min</div>
              <div className="text-[10px] font-medium text-slate-500">Per Session</div>
            </div>
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-2.5 text-center">
              <div className="text-base font-bold font-mono text-slate-900">3 Choices</div>
              <div className="text-[10px] font-medium text-slate-500">A, B, C Only</div>
            </div>
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-2.5 text-center">
              <div className="text-base font-bold font-mono text-slate-900">No Penalty</div>
              <div className="text-[10px] font-medium text-slate-500">Equal Weight</div>
            </div>
            <div className="rounded-xl border border-slate-200 bg-slate-50 p-2.5 text-center">
              <div className="text-base font-bold font-mono text-slate-900">~90 Sec</div>
              <div className="text-[10px] font-medium text-slate-500">Target Pace / Q</div>
            </div>
          </div>

          {/* Primary CTA Buttons */}
          <div className="flex flex-col sm:flex-row items-center justify-center gap-3 pt-2">
            <button
              onClick={() => handleLaunchMock('full_mock')}
              className="flex w-full sm:w-auto items-center justify-center space-x-2 rounded-xl bg-blue-600 px-8 py-3 text-xs sm:text-sm font-bold text-white shadow-md hover:bg-blue-700 transition-colors"
            >
              <Play className="w-4 h-4 fill-white" />
              <span>START {typeof selectedMockNum === 'number' ? `MOCK EXAM ${selectedMockNum}` : 'DYNAMIC MOCK'} (180 Q)</span>
            </button>

            <button
              onClick={onOpenTopicMastery}
              className="flex w-full sm:w-auto items-center justify-center space-x-2 rounded-xl border-2 border-blue-600 bg-blue-50/80 px-6 py-3 text-xs sm:text-sm font-bold text-blue-800 hover:bg-blue-100 transition-colors"
            >
              <Target className="w-4 h-4 text-blue-600" />
              <span>Practice by Topic (2 Mocks / Topic)</span>
            </button>

            <button
              onClick={() => setShowSecretSauceModal(true)}
              className="flex w-full sm:w-auto items-center justify-center space-x-2 rounded-xl border-2 border-indigo-600 bg-indigo-50/90 px-6 py-3 text-xs sm:text-sm font-bold text-indigo-900 hover:bg-indigo-100 transition-colors shadow-xs"
              title="Open Schweser Secret Sauce Book & High-Yield Master Formula Sheet"
            >
              <Bookmark className="w-4 h-4 text-indigo-600" />
              <span>Secret Sauce & Formulas</span>
            </button>

            <button
              onClick={() => setShowConfigModal(true)}
              className="flex w-full sm:w-auto items-center justify-center space-x-2 rounded-xl border border-slate-300 bg-white px-4 py-3 text-xs sm:text-sm font-semibold text-slate-700 hover:bg-slate-50 transition-colors"
            >
              <Sliders className="w-4 h-4 text-slate-500" />
              <span>Custom Config</span>
            </button>

            <button
              onClick={onViewInstructions}
              className="flex w-full sm:w-auto items-center justify-center space-x-1.5 rounded-xl border border-slate-300 bg-white px-4 py-3 text-xs sm:text-sm font-semibold text-slate-700 hover:bg-slate-50 transition-colors"
            >
              <BookOpen className="w-4 h-4 text-slate-500" />
              <span>Instructions</span>
            </button>
          </div>
        </div>

        {/* 2026 Topic Distribution Overview */}
        <div className="rounded-2xl border border-slate-300 bg-white p-6 shadow-xs">
          <div className="border-b border-slate-200 pb-3 mb-4 flex items-center justify-between">
            <div>
              <h2 className="text-base font-bold text-slate-900">Official 2026 Topic Structure & Session Split</h2>
              <p className="text-xs text-slate-500">Verified against official CFA Institute 2026 curriculum requirements</p>
            </div>
            <span className="text-xs font-mono font-bold text-blue-600 bg-blue-50 px-2.5 py-1 rounded border border-blue-200">
              100% Weight Sum
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Session 1 Topics */}
            <div className="space-y-2 rounded-xl bg-slate-50 p-4 border border-slate-200">
              <div className="text-xs font-bold uppercase tracking-wider text-slate-800 flex justify-between">
                <span>Session 1 (90 Questions)</span>
                <span className="font-mono text-slate-600">135 Minutes</span>
              </div>
              <ul className="divide-y divide-slate-200 text-xs">
                {[
                  { name: 'Ethical and Professional Standards', weight: '10–15%', qs: '22 Qs' },
                  { name: 'Quantitative Methods', weight: '11–14%', qs: '22 Qs' },
                  { name: 'Economics', weight: '6–9%', qs: '14 Qs' },
                  { name: 'Financial Statement Analysis', weight: '11–14%', qs: '22 Qs' },
                  { name: 'Corporate Finance', weight: '6–9%', qs: '10 Qs' }
                ].map((t, i) => (
                  <li key={i} className="flex justify-between py-2 items-center">
                    <span className="font-medium text-slate-800">{t.name}</span>
                    <div className="flex space-x-3 font-mono text-[11px]">
                      <span className="text-slate-500">{t.weight}</span>
                      <span className="font-bold text-slate-800">{t.qs}</span>
                    </div>
                  </li>
                ))}
              </ul>
            </div>

            {/* Session 2 Topics */}
            <div className="space-y-2 rounded-xl bg-slate-50 p-4 border border-slate-200">
              <div className="text-xs font-bold uppercase tracking-wider text-slate-800 flex justify-between">
                <span>Session 2 (90 Questions)</span>
                <span className="font-mono text-slate-600">135 Minutes</span>
              </div>
              <ul className="divide-y divide-slate-200 text-xs">
                {[
                  { name: 'Equities', weight: '11–14%', qs: '22 Qs' },
                  { name: 'Fixed Income', weight: '11–14%', qs: '22 Qs' },
                  { name: 'Derivatives and Risk Management', weight: '6–9%', qs: '14 Qs' },
                  { name: 'Alternative Investments', weight: '6–9%', qs: '14 Qs' },
                  { name: 'Portfolio Construction', weight: '8–12%', qs: '18 Qs' }
                ].map((t, i) => (
                  <li key={i} className="flex justify-between py-2 items-center">
                    <span className="font-medium text-slate-800">{t.name}</span>
                    <div className="flex space-x-3 font-mono text-[11px]">
                      <span className="text-slate-500">{t.weight}</span>
                      <span className="font-bold text-slate-800">{t.qs}</span>
                    </div>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </div>

        {/* Configuration Modal */}
        {showConfigModal && (
          <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/70 p-4 backdrop-blur-xs">
            <div className="w-full max-w-xl rounded-2xl border border-slate-300 bg-white p-6 shadow-2xl text-slate-900 max-h-[90vh] overflow-y-auto">
              <div className="flex items-center justify-between border-b border-slate-200 pb-3 mb-4">
                <h2 className="text-base font-bold text-slate-900 flex items-center space-x-2">
                  <Sliders className="w-5 h-5 text-blue-600" />
                  <span>Custom Exam Configuration</span>
                </h2>
                <button onClick={() => setShowConfigModal(false)} className="text-slate-400 hover:text-slate-700">
                  ✕
                </button>
              </div>

              <div className="space-y-4 text-xs">
                {/* Mock Set Selection */}
                <div>
                  <label className="block font-bold text-slate-700 mb-1.5">Select Mock Paper Set</label>
                  <div className="grid grid-cols-5 gap-1.5 font-mono text-center font-bold">
                    {[1, 2, 3, 4, 'dynamic'].map(num => (
                      <button
                        key={num}
                        onClick={() => setSelectedMockNum(num as any)}
                        className={`rounded-lg p-2 border ${
                          selectedMockNum === num
                            ? 'border-blue-600 bg-blue-50 text-blue-900 ring-1 ring-blue-600'
                            : 'border-slate-300 bg-white text-slate-700 hover:bg-slate-50'
                        }`}
                      >
                        {num === 'dynamic' ? 'Dynamic' : `Mock ${num}`}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Mode Selector */}
                <div>
                  <label className="block font-bold text-slate-700 mb-1.5">Exam Mode</label>
                  <div className="grid grid-cols-2 gap-2">
                    {[
                      { id: 'full_mock' as ExamMode, label: 'Full Mock (180 Qs • 2 Sessions)' },
                      { id: 'session_1_only' as ExamMode, label: 'Session 1 Only (90 Qs)' },
                      { id: 'session_2_only' as ExamMode, label: 'Session 2 Only (90 Qs)' },
                      { id: 'custom_practice' as ExamMode, label: 'Custom Practice Set' }
                    ].map(item => (
                      <button
                        key={item.id}
                        onClick={() => setMode(item.id)}
                        className={`rounded-lg p-2.5 text-left border font-semibold transition-colors ${
                          mode === item.id
                            ? 'border-blue-600 bg-blue-50 text-blue-900'
                            : 'border-slate-300 bg-white text-slate-700 hover:bg-slate-50'
                        }`}
                      >
                        {item.label}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Realism Setting */}
                <div>
                  <label className="block font-bold text-slate-700 mb-1.5">Realism Protocol</label>
                  <div className="grid grid-cols-3 gap-2">
                    {[
                      { id: 'strict' as ExamRealismMode, label: 'Strict Exam (No Pausing)' },
                      { id: 'standard' as ExamRealismMode, label: 'Standard Timed' },
                      { id: 'practice' as ExamRealismMode, label: 'Practice (Instant Feedback)' }
                    ].map(item => (
                      <button
                        key={item.id}
                        onClick={() => setRealism(item.id)}
                        className={`rounded-lg p-2.5 text-center border font-semibold transition-colors ${
                          realism === item.id
                            ? 'border-blue-600 bg-blue-50 text-blue-900'
                            : 'border-slate-300 bg-white text-slate-700 hover:bg-slate-50'
                        }`}
                      >
                        {item.label}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Custom Question Count (Only in Custom Practice) */}
                {mode === 'custom_practice' && (
                  <div>
                    <label className="block font-bold text-slate-700 mb-1.5">Question Count</label>
                    <div className="grid grid-cols-4 gap-2 font-mono font-bold">
                      {[15, 30, 60, 90].map(cnt => (
                        <button
                          key={cnt}
                          onClick={() => setCustomQuestionCount(cnt)}
                          className={`rounded-lg p-2 border text-center ${
                            customQuestionCount === cnt
                              ? 'border-blue-600 bg-blue-50 text-blue-900'
                              : 'border-slate-300 bg-white text-slate-700'
                          }`}
                        >
                          {cnt} Qs
                        </button>
                      ))}
                    </div>
                  </div>
                )}

                {/* Toggles */}
                <div className="space-y-2 border-t border-slate-200 pt-3">
                  <label className="flex items-center space-x-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={randomizeQuestions}
                      onChange={e => setRandomizeQuestions(e.target.checked)}
                      className="rounded text-blue-600"
                    />
                    <span className="font-medium text-slate-800">Randomize and interleave question order</span>
                  </label>
                  <label className={`flex items-start space-x-2.5 ${mode !== 'custom_practice' ? 'opacity-60 cursor-not-allowed' : 'cursor-pointer'}`}>
                    <input
                      type="checkbox"
                      checked={mode === 'custom_practice' ? randomizeChoices : false}
                      onChange={e => setRandomizeChoices(e.target.checked)}
                      disabled={mode !== 'custom_practice'}
                      className="rounded text-blue-600 mt-0.5"
                    />
                    <div>
                      <span className="font-medium text-slate-800">Randomize answer choices (A, B, C)</span>
                      <span className="block text-[11px] text-slate-500">
                        {mode === 'custom_practice'
                          ? 'Shuffle options for custom practice drills'
                          : 'Locked off for Mock Exams to preserve authentic CFA Institute paper structure & explanation alignment'}
                      </span>
                    </div>
                  </label>
                </div>
              </div>

              <div className="mt-6 flex justify-end space-x-2 border-t border-slate-200 pt-4">
                <button
                  onClick={() => setShowConfigModal(false)}
                  className="rounded-lg border border-slate-300 px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50"
                >
                  Cancel
                </button>
                <button
                  onClick={() => {
                    setShowConfigModal(false);
                    handleLaunchMock();
                  }}
                  className="rounded-lg bg-blue-600 px-6 py-2 text-xs font-bold text-white hover:bg-blue-700 shadow-sm"
                >
                  Launch Simulator
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Secret Sauce & Formula Sheet Modal */}
        <SecretSauceModal
          isOpen={showSecretSauceModal}
          onClose={() => setShowSecretSauceModal(false)}
          onSelectTopicPractice={() => {
            setShowSecretSauceModal(false);
            onOpenTopicMastery();
          }}
        />
      </main>

      {/* Mandatory Unobtrusive Disclaimer Footer (Prompt #103) */}
      <footer className="border-t border-slate-300 bg-white py-4 px-6 text-center text-xs text-slate-500">
        <div className="mx-auto max-w-5xl leading-relaxed">
          This is an independent practice simulator and is not affiliated with, endorsed by, or sponsored by CFA Institute. CFA® and CFA Institute® are registered trademarks of CFA Institute.
        </div>
      </footer>
    </div>
  );
};
