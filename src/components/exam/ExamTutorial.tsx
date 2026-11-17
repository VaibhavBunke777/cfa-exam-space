import React, { useState } from 'react';
import {
  MousePointerClick,
  ArrowRight,
  ArrowLeft,
  Menu,
  Star,
  Calculator,
  Clock,
  CheckCircle,
  Play,
  SkipForward
} from 'lucide-react';

interface ExamTutorialProps {
  onCompleteTutorial: () => void;
}

interface TutorialStep {
  title: string;
  description: string;
  icon: React.ReactNode;
  demoVisual: React.ReactNode;
}

export const ExamTutorial: React.FC<ExamTutorialProps> = ({ onCompleteTutorial }) => {
  const [currentStep, setCurrentStep] = useState<number>(0);

  const steps: TutorialStep[] = [
    {
      title: '1. Selecting an Answer',
      description: 'Click anywhere on the choice box (A, B, or C) or use keyboard keys A, B, or C to select your answer. Your selection is automatically saved in real time without needing a separate save button.',
      icon: <MousePointerClick className="w-6 h-6 text-blue-600" />,
      demoVisual: (
        <div className="space-y-2 p-2 max-w-md mx-auto">
          <div className="flex items-center space-x-3 rounded-lg border border-blue-600 bg-blue-50 p-3 shadow-xs">
            <span className="flex h-6 w-6 items-center justify-center rounded-full bg-blue-600 text-xs font-bold text-white">
              A
            </span>
            <span className="text-xs font-medium text-slate-800">Sample Selected Option A</span>
          </div>
          <div className="flex items-center space-x-3 rounded-lg border border-slate-200 bg-white p-3">
            <span className="flex h-6 w-6 items-center justify-center rounded-full border border-slate-400 text-xs font-bold text-slate-600">
              B
            </span>
            <span className="text-xs font-medium text-slate-800">Sample Option B</span>
          </div>
        </div>
      )
    },
    {
      title: '2. Moving to the Next Question',
      description: 'Click the "NEXT" button in the bottom toolbar or press the Right Arrow key on your keyboard to advance to the next question. Your answers and review flags will be preserved.',
      icon: <ArrowRight className="w-6 h-6 text-blue-600" />,
      demoVisual: (
        <div className="flex justify-center items-center py-4">
          <div className="flex items-center space-x-2 rounded bg-slate-800 px-4 py-2 text-xs font-semibold text-white shadow-sm border border-slate-700">
            <span>NEXT</span>
            <ArrowRight className="w-4 h-4" />
          </div>
        </div>
      )
    },
    {
      title: '3. Moving to the Previous Question',
      description: 'Click "PREVIOUS" or press the Left Arrow key to return to earlier questions. The Previous button is disabled on Question 1.',
      icon: <ArrowLeft className="w-6 h-6 text-blue-600" />,
      demoVisual: (
        <div className="flex justify-center items-center py-4">
          <div className="flex items-center space-x-2 rounded bg-slate-800 px-4 py-2 text-xs font-semibold text-white shadow-sm border border-slate-700">
            <ArrowLeft className="w-4 h-4" />
            <span>PREVIOUS</span>
          </div>
        </div>
      )
    },
    {
      title: '4. Question Navigator Drawer',
      description: 'The Question Navigator displays all questions 1 through 90. Clicking any number jumps directly to that question. Colors indicate if a question is Answered (filled), Unanswered (outline), or Marked (star).',
      icon: <Menu className="w-6 h-6 text-blue-600" />,
      demoVisual: (
        <div className="grid grid-cols-5 gap-1.5 max-w-xs mx-auto p-2 bg-slate-50 rounded border border-slate-200">
          <div className="flex h-8 items-center justify-center rounded bg-slate-800 text-xs font-mono font-bold text-white">1</div>
          <div className="relative flex h-8 items-center justify-center rounded bg-slate-800 text-xs font-mono font-bold text-amber-300">
            2 <Star className="absolute top-0.5 right-0.5 w-2.5 h-2.5 fill-amber-400 text-amber-400" />
          </div>
          <div className="flex h-8 items-center justify-center rounded bg-blue-600 ring-2 ring-blue-500 text-xs font-mono font-bold text-white">3</div>
          <div className="flex h-8 items-center justify-center rounded bg-slate-200 text-xs font-mono text-slate-700">4</div>
          <div className="flex h-8 items-center justify-center rounded bg-slate-200 text-xs font-mono text-slate-700">5</div>
        </div>
      )
    },
    {
      title: '5. Marking Questions for Review',
      description: 'Click "MARK FOR REVIEW" (or press M) to flag a question for later review. Marking does not affect whether the question is scored or answered.',
      icon: <Star className="w-6 h-6 text-amber-500 fill-amber-500" />,
      demoVisual: (
        <div className="flex justify-center items-center py-4">
          <div className="flex items-center space-x-2 rounded bg-amber-400 px-4 py-2 text-xs font-bold text-slate-950 shadow-sm">
            <Star className="w-4 h-4 fill-slate-950 text-slate-950" />
            <span>UNMARK REVIEW</span>
          </div>
        </div>
      )
    },
    {
      title: '6. On-Screen Financial Calculator',
      description: 'Click the "Calculator" button in the top header or press Esc to open/close the BA II Plus financial calculator. It supports TVM (N, I/Y, PV, PMT, FV, CPT), Cash Flows (NPV/IRR), and math functions.',
      icon: <Calculator className="w-6 h-6 text-blue-600" />,
      demoVisual: (
        <div className="flex justify-center items-center py-3">
          <div className="flex items-center space-x-2 rounded bg-blue-700 px-3.5 py-1.5 text-xs font-bold text-white shadow-sm">
            <Calculator className="w-4 h-4" />
            <span>Calculator [BA II Plus]</span>
          </div>
        </div>
      )
    },
    {
      title: '7. Remaining Time & Warning States',
      description: 'The top bar shows the authoritative countdown timer (135:00). It transitions to Amber at 30 minutes remaining and Critical Red at 5 minutes remaining.',
      icon: <Clock className="w-6 h-6 text-blue-600" />,
      demoVisual: (
        <div className="flex justify-center space-x-3 items-center py-3 font-mono text-xs">
          <div className="rounded border border-slate-700 bg-slate-800 px-2.5 py-1 text-slate-100 font-bold">
            02:14:30
          </div>
          <div className="rounded border border-amber-700 bg-amber-950 px-2.5 py-1 text-amber-300 font-bold">
            00:29:45 (Warning)
          </div>
          <div className="rounded border border-red-700 bg-red-950 px-2.5 py-1 text-red-300 font-bold">
            00:04:30 (Critical)
          </div>
        </div>
      )
    },
    {
      title: '8. Submitting a Session',
      description: 'When finished, click "SUBMIT SESSION". A confirmation modal will display any unanswered questions before locking Session 1 and granting your optional break.',
      icon: <CheckCircle className="w-6 h-6 text-emerald-600" />,
      demoVisual: (
        <div className="flex justify-center items-center py-4">
          <div className="flex items-center space-x-2 rounded bg-emerald-600 px-5 py-2.5 text-xs font-bold text-white shadow-md">
            <CheckCircle className="w-4 h-4" />
            <span>SUBMIT SESSION</span>
          </div>
        </div>
      )
    }
  ];

  const current = steps[currentStep];
  const isLast = currentStep === steps.length - 1;

  return (
    <div className="flex min-h-[calc(100vh-3.5rem)] flex-col items-center justify-center bg-slate-100 p-4 py-8">
      <div className="w-full max-w-2xl rounded-xl border border-slate-300 bg-white p-6 shadow-xl text-slate-900 md:p-8">
        {/* Header */}
        <div className="flex items-center justify-between border-b border-slate-200 pb-3">
          <div>
            <span className="text-[10px] font-bold uppercase tracking-wider text-blue-600">
              Interactive Tutorial • Step {currentStep + 1} of {steps.length}
            </span>
            <h1 className="text-lg font-bold text-slate-900 sm:text-xl">
              {current.title}
            </h1>
          </div>
          <button
            onClick={onCompleteTutorial}
            className="flex items-center space-x-1 text-xs font-semibold text-slate-500 hover:text-slate-800"
          >
            <span>Skip</span>
            <SkipForward className="w-3.5 h-3.5" />
          </button>
        </div>

        {/* Step Content */}
        <div className="my-6 space-y-4">
          <div className="flex items-start space-x-3 text-sm text-slate-700 leading-relaxed">
            <div className="mt-0.5 shrink-0">{current.icon}</div>
            <p>{current.description}</p>
          </div>

          <div className="my-4 rounded-lg border border-slate-200 bg-slate-50/70 p-4">
            {current.demoVisual}
          </div>
        </div>

        {/* Step Progress Dots */}
        <div className="flex justify-center space-x-1.5 mb-6">
          {steps.map((_, idx) => (
            <button
              key={idx}
              onClick={() => setCurrentStep(idx)}
              className={`h-2 rounded-full transition-all ${
                idx === currentStep ? 'w-6 bg-blue-600' : 'w-2 bg-slate-300 hover:bg-slate-400'
              }`}
            />
          ))}
        </div>

        {/* Action Controls */}
        <div className="flex items-center justify-between border-t border-slate-200 pt-4">
          <button
            onClick={() => setCurrentStep(prev => Math.max(0, prev - 1))}
            disabled={currentStep === 0}
            className="flex items-center space-x-1 rounded-lg border border-slate-300 bg-white px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50 disabled:opacity-30 disabled:cursor-not-allowed"
          >
            <ArrowLeft className="w-4 h-4" />
            <span>Previous</span>
          </button>

          {!isLast ? (
            <button
              onClick={() => setCurrentStep(prev => Math.min(steps.length - 1, prev + 1))}
              className="flex items-center space-x-1.5 rounded-lg bg-blue-600 px-5 py-2 text-xs font-bold text-white hover:bg-blue-700 shadow-sm"
            >
              <span>Next</span>
              <ArrowRight className="w-4 h-4" />
            </button>
          ) : (
            <button
              onClick={onCompleteTutorial}
              className="flex items-center space-x-2 rounded-lg bg-emerald-600 px-6 py-2.5 text-xs font-bold text-white shadow-md hover:bg-emerald-700 transition-colors"
            >
              <Play className="w-4 h-4 fill-white" />
              <span>START SESSION 1</span>
            </button>
          )}
        </div>
      </div>
    </div>
  );
};
