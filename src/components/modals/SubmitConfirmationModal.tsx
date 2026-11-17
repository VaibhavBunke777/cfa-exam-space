import React, { useState } from 'react';
import { AlertTriangle, X, ArrowLeft } from 'lucide-react';

interface SubmitConfirmationModalProps {
  isOpen: boolean;
  sessionNum: 1 | 2;
  totalQuestions: number;
  answeredCount: number;
  markedCount: number;
  onConfirmSubmit: () => void;
  onReviewUnanswered: () => void;
  onCancel: () => void;
}

export const SubmitConfirmationModal: React.FC<SubmitConfirmationModalProps> = ({
  isOpen,
  sessionNum,
  totalQuestions,
  answeredCount,
  markedCount,
  onConfirmSubmit,
  onReviewUnanswered,
  onCancel
}) => {
  const [isSubmitting, setIsSubmitting] = useState<boolean>(false);

  if (!isOpen) return null;

  const unansweredCount = Math.max(0, totalQuestions - answeredCount);

  const handleSubmitClick = () => {
    if (isSubmitting) return;
    setIsSubmitting(true);
    onConfirmSubmit();
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/70 p-4 backdrop-blur-xs">
      <div className="w-full max-w-lg rounded-xl border border-slate-300 bg-white p-6 shadow-2xl animate-in fade-in zoom-in-95 duration-150 text-slate-900">
        {/* Modal Header */}
        <div className="flex items-center justify-between border-b border-slate-200 pb-3">
          <div className="flex items-center space-x-2.5">
            <div className="flex h-9 w-9 items-center justify-center rounded-full bg-blue-100 text-blue-700 font-bold">
              {sessionNum}
            </div>
            <div>
              <h2 className="text-base font-bold text-slate-900">
                Submit Session {sessionNum}?
              </h2>
              <p className="text-xs text-slate-500">
                You will not be able to return to this session after submission.
              </p>
            </div>
          </div>
          <button
            onClick={onCancel}
            disabled={isSubmitting}
            className="rounded p-1 text-slate-400 hover:bg-slate-100 hover:text-slate-700"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Question Breakdown Summary */}
        <div className="my-5 rounded-lg border border-slate-200 bg-slate-50 p-4">
          <div className="text-xs font-bold uppercase tracking-wider text-slate-500 mb-3">
            Session {sessionNum} Summary
          </div>
          <div className="grid grid-cols-3 gap-3 text-center">
            <div className="rounded border border-slate-200 bg-white p-2.5">
              <div className="text-2xl font-bold font-mono text-slate-800">
                {answeredCount}
              </div>
              <div className="text-xs font-semibold text-slate-500">Answered</div>
            </div>
            <div className={`rounded border p-2.5 ${
              unansweredCount > 0 ? 'border-amber-300 bg-amber-50/70' : 'border-slate-200 bg-white'
            }`}>
              <div className={`text-2xl font-bold font-mono ${
                unansweredCount > 0 ? 'text-amber-700' : 'text-slate-800'
              }`}>
                {unansweredCount}
              </div>
              <div className="text-xs font-semibold text-slate-500">Unanswered</div>
            </div>
            <div className="rounded border border-slate-200 bg-white p-2.5">
              <div className="text-2xl font-bold font-mono text-slate-800">
                {markedCount}
              </div>
              <div className="text-xs font-semibold text-slate-500">Marked</div>
            </div>
          </div>
        </div>

        {/* Warning Alert for Unanswered Questions */}
        {unansweredCount > 0 && (
          <div className="mb-5 flex items-start space-x-3 rounded-lg border border-amber-300 bg-amber-50 p-3.5 text-amber-900 text-xs leading-relaxed">
            <AlertTriangle className="w-5 h-5 text-amber-600 shrink-0 mt-0.5" />
            <div>
              <strong>You have {unansweredCount} unanswered question{unansweredCount > 1 ? 's' : ''}.</strong>
              <p className="mt-0.5 text-amber-800">
                There is <strong>no penalty for incorrect answers</strong> on the CFA exam. We strongly recommend making an educated guess on every question before submitting.
              </p>
            </div>
          </div>
        )}

        {/* Action Buttons */}
        <div className="flex flex-col-reverse gap-2 sm:flex-row sm:justify-end">
          {unansweredCount > 0 && (
            <button
              onClick={onReviewUnanswered}
              disabled={isSubmitting}
              className="flex items-center justify-center space-x-1.5 rounded-lg border border-slate-300 bg-white px-4 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-50"
            >
              <ArrowLeft className="w-4 h-4" />
              <span>Review Unanswered</span>
            </button>
          )}

          <button
            onClick={onCancel}
            disabled={isSubmitting}
            className="rounded-lg border border-slate-300 bg-white px-4 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-50"
          >
            Cancel
          </button>

          <button
            onClick={handleSubmitClick}
            disabled={isSubmitting}
            className="flex items-center justify-center space-x-1.5 rounded-lg bg-red-600 px-5 py-2.5 text-xs font-bold text-white hover:bg-red-700 shadow-sm disabled:opacity-50"
          >
            {isSubmitting ? (
              <span>Submitting...</span>
            ) : (
              <span>Submit Session {sessionNum}</span>
            )}
          </button>
        </div>
      </div>
    </div>
  );
};
