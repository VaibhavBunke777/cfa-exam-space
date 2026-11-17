import React from 'react';
import { Star, ChevronLeft, ChevronRight, CheckSquare } from 'lucide-react';

interface ExamBottomBarProps {
  currentIndex: number;
  totalQuestions: number;
  isMarked: boolean;
  onToggleMark: () => void;
  onPrev: () => void;
  onNext: () => void;
  onSubmitSession: () => void;
  answeredCount: number;
  markedCount: number;
}

export const ExamBottomBar: React.FC<ExamBottomBarProps> = ({
  currentIndex,
  totalQuestions,
  isMarked,
  onToggleMark,
  onPrev,
  onNext,
  onSubmitSession,
  answeredCount,
  markedCount
}) => {
  const isFirst = currentIndex === 0;
  const isLast = currentIndex === totalQuestions - 1;
  const unansweredCount = Math.max(0, totalQuestions - answeredCount);

  return (
    <footer className="sticky bottom-0 z-40 flex h-16 w-full items-center justify-between border-t border-slate-300 bg-slate-900 px-4 text-slate-100 shadow-lg">
      {/* Left: Mark for Review Toggle Button */}
      <div className="flex items-center space-x-2">
        <button
          onClick={onToggleMark}
          className={`flex items-center space-x-2 rounded px-3 py-2 text-xs font-bold transition-colors ${
            isMarked
              ? 'bg-amber-400 text-slate-950 hover:bg-amber-300 shadow-xs'
              : 'bg-slate-800 text-slate-200 hover:bg-slate-700 border border-slate-700'
          }`}
          title="Toggle Mark for Review (Shortcut: M)"
        >
          <Star
            className={`w-4 h-4 ${
              isMarked ? 'fill-slate-950 text-slate-950' : 'text-amber-400'
            }`}
          />
          <span>{isMarked ? 'UNMARK REVIEW' : 'MARK FOR REVIEW'}</span>
        </button>
      </div>

      {/* Center: Progress & Status Metrics */}
      <div className="hidden items-center space-x-3 text-xs md:flex">
        <span className="text-slate-300">
          <strong className="text-white font-mono">{answeredCount}</strong> of{' '}
          <strong className="text-white font-mono">{totalQuestions}</strong> Answered
        </span>
        <span className="text-slate-600">•</span>
        <span className="text-slate-400">
          <strong className="text-slate-200 font-mono">{unansweredCount}</strong> Unanswered
        </span>
        <span className="text-slate-600">•</span>
        <span className="text-slate-400">
          <strong className="text-amber-400 font-mono">{markedCount}</strong> Marked
        </span>
      </div>

      {/* Right: Previous, Next & Submit Session */}
      <div className="flex items-center space-x-2 sm:space-x-3">
        <button
          onClick={onPrev}
          disabled={isFirst}
          className="flex items-center space-x-1 rounded bg-slate-800 px-3 py-2 text-xs font-semibold text-slate-200 hover:bg-slate-700 disabled:opacity-40 disabled:hover:bg-slate-800 border border-slate-700 transition-colors"
          title="Previous Question (Left Arrow)"
        >
          <ChevronLeft className="w-4 h-4" />
          <span className="hidden sm:inline">PREVIOUS</span>
        </button>

        {!isLast ? (
          <button
            onClick={onNext}
            className="flex items-center space-x-1 rounded bg-slate-800 px-3.5 py-2 text-xs font-semibold text-slate-100 hover:bg-slate-700 border border-slate-600 transition-colors"
            title="Next Question (Right Arrow)"
          >
            <span>NEXT</span>
            <ChevronRight className="w-4 h-4" />
          </button>
        ) : (
          <button
            onClick={onSubmitSession}
            className="flex items-center space-x-1.5 rounded bg-emerald-600 px-4 py-2 text-xs font-bold text-white hover:bg-emerald-500 shadow-md transition-colors"
          >
            <CheckSquare className="w-4 h-4" />
            <span>SUBMIT SESSION</span>
          </button>
        )}

        {/* Global Submit Session Button on Demand */}
        {!isLast && (
          <button
            onClick={onSubmitSession}
            className="rounded bg-slate-800 hover:bg-slate-700 px-2.5 py-2 text-xs font-medium text-slate-300 border border-slate-700 hidden lg:inline"
          >
            Submit Session
          </button>
        )}
      </div>
    </footer>
  );
};
