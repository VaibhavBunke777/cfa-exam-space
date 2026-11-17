import React, { useState } from 'react';
import { ShieldCheck, ArrowRight, ArrowLeft, BookOpen, Clock } from 'lucide-react';

interface CandidateInstructionsProps {
  onProceedToTutorial: () => void;
  onBackToLanding: () => void;
}

export const CandidateInstructions: React.FC<CandidateInstructionsProps> = ({
  onProceedToTutorial,
  onBackToLanding
}) => {
  const [hasAcknowledged, setHasAcknowledged] = useState<boolean>(false);

  return (
    <div className="flex min-h-[calc(100vh-3.5rem)] flex-col items-center justify-center bg-slate-100 p-4 py-8">
      <div className="w-full max-w-3xl rounded-xl border border-slate-300 bg-white p-6 shadow-xl text-slate-900 md:p-10">
        {/* Header */}
        <div className="flex items-center space-x-3 border-b border-slate-200 pb-4">
          <div className="flex h-12 w-12 items-center justify-center rounded-lg bg-blue-100 text-blue-800">
            <ShieldCheck className="w-7 h-7" />
          </div>
          <div>
            <h1 className="text-xl font-bold text-slate-900 sm:text-2xl">
              Candidate Examination Instructions
            </h1>
            <p className="text-xs text-slate-500">
              CFA® Level I Computer-Based Testing (CBT) Standard Protocols
            </p>
          </div>
        </div>

        {/* Instructions Body */}
        <div className="my-6 space-y-4 text-sm text-slate-700 leading-relaxed">
          <div className="rounded-lg bg-slate-50 p-4 border border-slate-200">
            <h2 className="text-xs font-bold uppercase tracking-wider text-slate-800 mb-2 flex items-center space-x-1.5">
              <BookOpen className="w-4 h-4 text-blue-600" />
              <span>Exam Structure & Scoring Rules</span>
            </h2>
            <ul className="space-y-2 list-disc list-inside text-xs sm:text-sm text-slate-700">
              <li>
                <strong>Answer All Questions:</strong> Each question consists of a problem statement and <strong>three answer choices (A, B, C)</strong>. Exactly one choice is correct.
              </li>
              <li>
                <strong>No Negative Marking:</strong> All questions carry equal weight. There is <strong>no penalty for incorrect answers</strong>. If you are unsure, make an educated guess.
              </li>
              <li>
                <strong>Two Distinct Sessions:</strong> The full mock exam is partitioned into Session 1 and Session 2 (90 questions and 135 minutes each).
              </li>
              <li>
                <strong>Navigation & Review:</strong> You may move freely back and forth between questions within the active session. You can <strong>Mark questions for Review</strong> to revisit them before submission.
              </li>
              <li>
                <strong>Continuous Timer:</strong> The countdown timer continues uninterrupted while navigating, marking, or using the on-screen financial calculator.
              </li>
              <li>
                <strong>Session Finality:</strong> Session 1 must be submitted before taking a break or beginning Session 2. <strong>Once a session is submitted, it cannot be reopened or edited.</strong>
              </li>
            </ul>
          </div>

          <div className="rounded-lg bg-amber-50/70 p-4 border border-amber-200/80 text-amber-950 text-xs">
            <div className="font-bold flex items-center space-x-1.5 mb-1 text-amber-900">
              <Clock className="w-4 h-4 text-amber-700" />
              <span>Time Management & Auto-Submission</span>
            </div>
            <p>
              When the session timer reaches <strong>00:00:00</strong>, your session will automatically lock and submit all recorded responses. Periodic autosaving is performed continuously in the background.
            </p>
          </div>
        </div>

        {/* Required Checkbox Acknowledgement */}
        <div className="border-t border-slate-200 pt-6">
          <label className="flex items-start space-x-3 cursor-pointer select-none rounded-lg border border-slate-300 bg-slate-50 p-4 hover:bg-slate-100/70 transition-colors">
            <input
              type="checkbox"
              checked={hasAcknowledged}
              onChange={e => setHasAcknowledged(e.target.checked)}
              className="mt-0.5 h-4 w-4 rounded border-slate-300 text-blue-600 focus:ring-blue-500"
            />
            <span className="text-sm font-semibold text-slate-800">
              I have read, understood, and agree to abide by the candidate exam instructions and testing software rules.
            </span>
          </label>
        </div>

        {/* Action Buttons */}
        <div className="mt-6 flex flex-col-reverse justify-between gap-3 sm:flex-row">
          <button
            onClick={onBackToLanding}
            className="flex items-center justify-center space-x-1.5 rounded-lg border border-slate-300 bg-white px-5 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 transition-colors"
          >
            <ArrowLeft className="w-4 h-4" />
            <span>Back to Start</span>
          </button>

          <button
            onClick={onProceedToTutorial}
            disabled={!hasAcknowledged}
            className="flex items-center justify-center space-x-2 rounded-lg bg-blue-600 px-6 py-2.5 text-xs font-bold text-white shadow-md hover:bg-blue-700 disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
          >
            <span>CONTINUE TO SOFTWARE TUTORIAL</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>
    </div>
  );
};
