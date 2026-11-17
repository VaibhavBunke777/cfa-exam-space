import React from 'react';
import { Star, X } from 'lucide-react';
import { ChoiceKey, Question } from '../../types';

interface QuestionNavigatorProps {
  questions: Question[];
  currentIndex: number;
  answers: Record<string, ChoiceKey>;
  marked: Record<string, boolean>;
  onSelectQuestion: (index: number) => void;
  isOpen: boolean;
  onClose: () => void;
}

export const QuestionNavigator: React.FC<QuestionNavigatorProps> = ({
  questions,
  currentIndex,
  answers,
  marked,
  onSelectQuestion,
  isOpen,
  onClose
}) => {
  // Jump to first unanswered
  const jumpToFirstUnanswered = () => {
    const idx = questions.findIndex(q => !answers[q.id]);
    if (idx !== -1) {
      onSelectQuestion(idx);
    }
  };

  // Jump to first marked
  const jumpToFirstMarked = () => {
    const idx = questions.findIndex(q => !!marked[q.id]);
    if (idx !== -1) {
      onSelectQuestion(idx);
    }
  };

  const totalCount = questions.length;
  const answeredCount = Object.keys(answers).length;
  const markedCount = Object.values(marked).filter(Boolean).length;
  const unansweredCount = Math.max(0, totalCount - answeredCount);

  return (
    <aside
      className={`fixed inset-y-14 right-0 z-30 w-80 transform border-l border-slate-300 bg-white p-4 shadow-xl transition-transform duration-200 ease-in-out lg:static lg:block lg:w-72 lg:transform-none lg:shadow-none ${
        isOpen ? 'translate-x-0' : 'translate-x-full lg:translate-x-0'
      }`}
    >
      <div className="flex h-full flex-col">
        {/* Navigator Header */}
        <div className="flex items-center justify-between border-b border-slate-200 pb-3">
          <div>
            <h2 className="text-xs font-bold uppercase tracking-wider text-slate-800">
              Question Navigator
            </h2>
            <div className="text-[11px] text-slate-500">
              {answeredCount} of {totalCount} Answered
            </div>
          </div>
          <button
            onClick={onClose}
            className="rounded p-1 text-slate-400 hover:bg-slate-100 hover:text-slate-700 lg:hidden"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Quick Jump Buttons */}
        <div className="grid grid-cols-2 gap-2 py-3">
          <button
            onClick={jumpToFirstUnanswered}
            disabled={unansweredCount === 0}
            className="flex items-center justify-center space-x-1 rounded bg-slate-100 px-2 py-1.5 text-[11px] font-semibold text-slate-700 hover:bg-slate-200 disabled:opacity-40 transition-colors"
          >
            <span>Review Blank</span>
            <span className="font-mono text-slate-500 font-bold">({unansweredCount})</span>
          </button>
          <button
            onClick={jumpToFirstMarked}
            disabled={markedCount === 0}
            className="flex items-center justify-center space-x-1 rounded bg-amber-50 px-2 py-1.5 text-[11px] font-semibold text-amber-800 hover:bg-amber-100 disabled:opacity-40 transition-colors border border-amber-200/60"
          >
            <Star className="w-3 h-3 fill-amber-500 text-amber-500" />
            <span>Marked ({markedCount})</span>
          </button>
        </div>

        {/* Question Grid 1..90 */}
        <div className="flex-1 overflow-y-auto pr-1 py-1">
          <div className="grid grid-cols-5 gap-1.5">
            {questions.map((q, idx) => {
              const isAnswered = !!answers[q.id];
              const isMarked = !!marked[q.id];
              const isCurrent = idx === currentIndex;

              return (
                <button
                  key={q.id}
                  onClick={() => {
                    onSelectQuestion(idx);
                    if (window.innerWidth < 1024) onClose();
                  }}
                  className={`relative flex h-9 w-full items-center justify-center rounded text-xs font-semibold font-mono transition-all ${
                    isCurrent
                      ? 'bg-blue-600 text-white ring-2 ring-blue-600 ring-offset-2 shadow-sm'
                      : isAnswered && isMarked
                      ? 'bg-slate-800 text-amber-300 font-bold border border-slate-700'
                      : isAnswered
                      ? 'bg-slate-800 text-white font-medium hover:bg-slate-700'
                      : isMarked
                      ? 'bg-amber-100 text-amber-900 border border-amber-400 font-bold'
                      : 'bg-slate-100 text-slate-700 border border-slate-200 hover:bg-slate-200'
                  }`}
                >
                  <span>{idx + 1}</span>

                  {/* Marked Star badge on corner */}
                  {isMarked && (
                    <Star
                      className={`absolute top-0.5 right-0.5 w-2.5 h-2.5 ${
                        isCurrent || isAnswered
                          ? 'fill-amber-400 text-amber-400'
                          : 'fill-amber-600 text-amber-600'
                      }`}
                    />
                  )}
                </button>
              );
            })}
          </div>
        </div>

        {/* Subtle Legend */}
        <div className="border-t border-slate-200 pt-3 text-[11px] text-slate-600 space-y-1.5">
          <div className="text-[10px] uppercase font-bold text-slate-400 tracking-wider">
            Navigator Legend
          </div>
          <div className="grid grid-cols-2 gap-1.5 text-[11px]">
            <div className="flex items-center space-x-1.5">
              <span className="h-3 w-3 rounded bg-slate-800" />
              <span>Answered</span>
            </div>
            <div className="flex items-center space-x-1.5">
              <span className="h-3 w-3 rounded border border-slate-300 bg-slate-100" />
              <span>Unanswered</span>
            </div>
            <div className="flex items-center space-x-1.5">
              <div className="relative flex h-3 w-3 items-center justify-center rounded bg-amber-100 border border-amber-400">
                <Star className="w-2 h-2 fill-amber-500 text-amber-500" />
              </div>
              <span>Marked</span>
            </div>
            <div className="flex items-center space-x-1.5">
              <span className="h-3 w-3 rounded bg-blue-600 ring-1 ring-blue-400" />
              <span>Current</span>
            </div>
          </div>
        </div>
      </div>
    </aside>
  );
};
