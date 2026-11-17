import React from 'react';
import { Play, Home, Clock, AlertCircle, CheckCircle2, Bookmark } from 'lucide-react';
import { ExamConfig } from '../../types';

interface ExamPausedModalProps {
  isOpen: boolean;
  onResume: () => void;
  onReturnToHome: () => void;
  remainingSeconds: number;
  sessionNum: 1 | 2;
  currentQuestionIndex: number;
  totalQuestions: number;
  answeredCount: number;
  markedCount: number;
  config: ExamConfig;
}

export const ExamPausedModal: React.FC<ExamPausedModalProps> = ({
  isOpen,
  onResume,
  onReturnToHome,
  remainingSeconds,
  sessionNum,
  currentQuestionIndex,
  totalQuestions,
  answeredCount,
  markedCount,
  config
}) => {
  if (!isOpen) return null;

  const formatTime = (secs: number) => {
    const h = Math.floor(secs / 3600);
    const m = Math.floor((secs % 3600) / 60);
    const s = secs % 60;
    return `${h.toString().padStart(2, '0')}:${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
  };

  const isPracticeMode = config.realism === 'practice' || (config.session1TimeLimitSec === 0 && config.session2TimeLimitSec === 0);

  const title = config.mode === 'topic_mock' && config.topicName
    ? `${config.topicName} — Topic Mock ${config.topicMockNumber || 1}`
    : config.mockExamNumber && config.mockExamNumber !== 'dynamic'
    ? `CFA Level I — Mock Exam ${config.mockExamNumber}`
    : 'CFA Level I — Mock Exam';

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/85 backdrop-blur-sm p-4 animate-in fade-in duration-200">
      <div className="w-full max-w-lg rounded-2xl bg-white p-6 sm:p-8 shadow-2xl border border-slate-200 flex flex-col items-center text-center">
        {/* Animated Pause Badge */}
        <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-2xl bg-amber-50 text-amber-600 border border-amber-200 shadow-xs">
          <div className="flex space-x-1.5 items-center">
            <div className="w-2 h-7 bg-amber-600 rounded-xs animate-pulse"></div>
            <div className="w-2 h-7 bg-amber-600 rounded-xs animate-pulse"></div>
          </div>
        </div>

        {/* Modal Titles */}
        <h2 className="text-2xl font-black text-slate-900 tracking-tight sm:text-3xl">
          Exam Paused
        </h2>
        <p className="mt-1.5 text-sm text-slate-600 max-w-sm">
          Your exam timer and progress are securely frozen. No time will be lost while you are away.
        </p>

        {/* Current Exam & Frozen Timer Card */}
        <div className="my-6 w-full rounded-xl bg-slate-50 p-4 border border-slate-200/90 text-left space-y-3">
          <div className="flex items-center justify-between border-b border-slate-200 pb-2.5">
            <div>
              <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400">
                Active Assessment
              </span>
              <div className="text-sm font-bold text-slate-900 line-clamp-1">
                {title}
              </div>
            </div>
            <span className="rounded bg-blue-100 text-blue-800 text-xs font-bold px-2 py-0.5 border border-blue-200 shrink-0">
              {config.mode === 'topic_mock' ? 'Topic Mock' : `Session ${sessionNum}`}
            </span>
          </div>

          {/* Frozen Time Display */}
          <div className="flex items-center justify-between pt-1">
            <div className="flex items-center space-x-2 text-slate-700 text-xs font-medium">
              <Clock className="w-4 h-4 text-amber-600" />
              <span>{isPracticeMode ? 'Practice Mode' : 'Time Remaining (Frozen):'}</span>
            </div>
            {!isPracticeMode && (
              <span className="font-mono text-base font-extrabold text-amber-700 bg-amber-50 px-2.5 py-0.5 rounded border border-amber-200">
                {formatTime(remainingSeconds)}
              </span>
            )}
          </div>

          {/* Progress Indicators */}
          <div className="grid grid-cols-3 gap-2 pt-2 border-t border-slate-200 text-center">
            <div className="bg-white p-2 rounded-lg border border-slate-200">
              <div className="text-[10px] uppercase font-semibold text-slate-500">Current Q</div>
              <div className="text-sm font-bold text-slate-800 font-mono">
                {currentQuestionIndex + 1}/{totalQuestions}
              </div>
            </div>
            <div className="bg-white p-2 rounded-lg border border-slate-200">
              <div className="text-[10px] uppercase font-semibold text-slate-500 flex items-center justify-center space-x-0.5">
                <CheckCircle2 className="w-3 h-3 text-emerald-600" />
                <span>Answered</span>
              </div>
              <div className="text-sm font-bold text-emerald-700 font-mono">
                {answeredCount}
              </div>
            </div>
            <div className="bg-white p-2 rounded-lg border border-slate-200">
              <div className="text-[10px] uppercase font-semibold text-slate-500 flex items-center justify-center space-x-0.5">
                <Bookmark className="w-3 h-3 text-amber-600" />
                <span>Marked</span>
              </div>
              <div className="text-sm font-bold text-amber-700 font-mono">
                {markedCount}
              </div>
            </div>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="w-full space-y-2.5">
          <button
            onClick={onResume}
            className="flex items-center justify-center space-x-2 w-full rounded-xl bg-blue-600 hover:bg-blue-700 px-4 py-3.5 text-sm font-bold text-white shadow-md transition-all hover:shadow-lg active:scale-[0.99]"
          >
            <Play className="w-4 h-4 fill-white" />
            <span>Resume Exam Now</span>
          </button>

          <button
            onClick={onReturnToHome}
            className="flex items-center justify-center space-x-2 w-full rounded-xl border border-slate-300 bg-white hover:bg-slate-50 px-4 py-2.5 text-xs font-semibold text-slate-700 transition-colors"
          >
            <Home className="w-3.5 h-3.5 text-slate-500" />
            <span>Save Progress & Return to Dashboard</span>
          </button>
        </div>

        <p className="mt-4 text-[11px] text-slate-400 flex items-center space-x-1">
          <AlertCircle className="w-3 h-3" />
          <span>You can safely close the window; your mock will be waiting on your dashboard.</span>
        </p>
      </div>
    </div>
  );
};
