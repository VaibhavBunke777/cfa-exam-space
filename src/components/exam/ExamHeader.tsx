import React, { useEffect, useState } from 'react';
import { Calculator, Maximize, Minimize, Menu, Pause, Play, AlertTriangle, LogOut, Zap } from 'lucide-react';
import { ExamConfig } from '../../types';

interface ExamHeaderProps {
  sessionNum: 1 | 2;
  currentQuestionIndex: number;
  totalQuestions: number;
  remainingSeconds: number;
  timeSpentSec?: number;
  isPaused: boolean;
  onTogglePause?: () => void;
  onOpenCalculator: () => void;
  onToggleNavigator: () => void;
  onExitExam?: () => void;
  config: ExamConfig;
}

export const ExamHeader: React.FC<ExamHeaderProps> = ({
  sessionNum,
  currentQuestionIndex,
  totalQuestions,
  remainingSeconds,
  timeSpentSec = 0,
  isPaused,
  onTogglePause,
  onOpenCalculator,
  onToggleNavigator,
  onExitExam,
  config
}) => {
  const [isFullscreen, setIsFullscreen] = useState<boolean>(false);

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

  // Timer formatting
  const formatTime = (secs: number) => {
    const h = Math.floor(secs / 3600);
    const m = Math.floor((secs % 3600) / 60);
    const s = secs % 60;
    return `${h.toString().padStart(2, '0')}:${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
  };

  const isPracticeMode = config.realism === 'practice' || (config.session1TimeLimitSec === 0 && config.session2TimeLimitSec === 0);

  // Timer status: normal > 30m, warning <= 30m, critical <= 5m
  const isCritical = !isPracticeMode && remainingSeconds <= 300; // <= 5 mins
  const isWarning = !isPracticeMode && remainingSeconds <= 1800 && !isCritical; // <= 30 mins

  const displayTitle = config.mode === 'topic_mock' && config.topicName
    ? config.topicName
    : 'CFA Level I — Mock Exam';

  return (
    <header className="sticky top-0 z-40 flex h-14 w-full items-center justify-between border-b border-slate-300 bg-slate-900 px-4 text-slate-100 shadow-md">
      {/* Left: Exam Branding */}
      <div className="flex items-center space-x-3">
        <button
          onClick={onToggleNavigator}
          className="rounded p-1.5 text-slate-300 hover:bg-slate-800 hover:text-white lg:hidden"
          title="Toggle Question Navigator"
        >
          <Menu className="w-5 h-5" />
        </button>
        <div>
          <span className="text-sm font-bold tracking-wide uppercase text-slate-100 line-clamp-1 max-w-[200px] sm:max-w-xs md:max-w-md">
            {displayTitle}
          </span>
          <span className="hidden text-xs text-slate-400 sm:inline ml-2">
            {config.mode === 'topic_mock' ? `Mock ${config.topicMockNumber || 1}` : '2026 Simulation'}
          </span>
        </div>
      </div>

      {/* Center: Session and Question Progress */}
      <div className="flex items-center space-x-2 text-xs">
        <span className="rounded bg-blue-950/80 px-2.5 py-1 font-bold text-blue-300 border border-blue-800">
          {config.mode === 'topic_mock' ? 'Topic Mock' : `Session ${sessionNum}`}
        </span>
        <span className="text-slate-300 font-medium hidden sm:inline">
          Question <strong className="text-white font-mono">{currentQuestionIndex + 1}</strong> of{' '}
          <strong className="text-white font-mono">{totalQuestions}</strong>
        </span>
      </div>

      {/* Right: Timer, Calculator, Tools */}
      <div className="flex items-center space-x-2 sm:space-x-3">
        {/* Authoritative Timer / Practice Stopwatch */}
        {isPracticeMode ? (
          <div className="flex items-center space-x-1.5 rounded px-2.5 py-1 font-mono text-sm font-bold bg-emerald-950 text-emerald-300 border border-emerald-800">
            <Zap className="w-3.5 h-3.5 text-emerald-400" />
            <span className="text-[10px] uppercase tracking-wider text-emerald-400 font-sans hidden md:inline">
              Practice:
            </span>
            <span>{formatTime(timeSpentSec)}</span>
          </div>
        ) : (
          <div
            className={`flex items-center space-x-1.5 rounded px-2.5 py-1 font-mono text-sm font-bold transition-colors ${
              isCritical
                ? 'bg-red-950 text-red-300 border border-red-700 animate-pulse'
                : isWarning
                ? 'bg-amber-950 text-amber-300 border border-amber-700'
                : 'bg-slate-800 text-slate-100 border border-slate-700'
            }`}
          >
            {isCritical && <AlertTriangle className="w-3.5 h-3.5 text-red-400 mr-0.5" />}
            <span className="text-[10px] uppercase tracking-wider text-slate-400 font-sans hidden md:inline">
              Time Left:
            </span>
            <span>{formatTime(remainingSeconds)}</span>
          </div>
        )}

        {/* Pause Button - Universally available in all mocks, sessions, and topic exams */}
        {onTogglePause && (
          <button
            onClick={onTogglePause}
            className={`flex items-center space-x-1.5 rounded px-2.5 py-1.5 text-xs font-semibold border transition-all ${
              isPaused
                ? 'bg-emerald-700 hover:bg-emerald-600 text-white border-emerald-500 shadow-xs ring-1 ring-emerald-400'
                : 'bg-slate-800 hover:bg-slate-700 text-slate-200 border-slate-700'
            }`}
            title={isPaused ? 'Resume Exam' : 'Pause Exam'}
          >
            {isPaused ? <Play className="w-3.5 h-3.5 fill-white text-white" /> : <Pause className="w-3.5 h-3.5 text-amber-400" />}
            <span className="hidden sm:inline">{isPaused ? 'Resume' : 'Pause'}</span>
          </button>
        )}

        {/* Financial Calculator Trigger Button */}
        <button
          onClick={onOpenCalculator}
          className="flex items-center space-x-1.5 rounded bg-blue-700 hover:bg-blue-600 px-2.5 py-1.5 text-xs font-semibold text-white shadow-xs transition-colors"
          title="Open Financial Calculator"
        >
          <Calculator className="w-4 h-4" />
          <span className="hidden sm:inline">Calculator</span>
        </button>

        {/* Fullscreen Button */}
        <button
          onClick={toggleFullscreen}
          className="rounded p-1.5 text-slate-300 hover:bg-slate-800 hover:text-white transition-colors hidden md:block"
          title={isFullscreen ? 'Exit Fullscreen' : 'Enter Fullscreen'}
        >
          {isFullscreen ? <Minimize className="w-4 h-4" /> : <Maximize className="w-4 h-4" />}
        </button>

        {/* Exit / Reset Button */}
        {onExitExam && (
          <button
            onClick={onExitExam}
            className="rounded p-1.5 text-slate-400 hover:bg-red-950 hover:text-red-300 transition-colors"
            title="Exit / Reset Exam"
          >
            <LogOut className="w-4 h-4" />
          </button>
        )}
      </div>
    </header>
  );
};
