import React, { useState, useEffect } from 'react';
import {
  History,
  TrendingUp,
  ArrowLeft,
  Trash2,
  Calendar,
  ChevronRight
} from 'lucide-react';
import { ExamAttempt } from '../../types';
import { StorageService } from '../../services/storageService';

interface ExamHistoryViewProps {
  onSelectAttempt: (attempt: ExamAttempt) => void;
  onBackToHome: () => void;
}

export const ExamHistoryView: React.FC<ExamHistoryViewProps> = ({
  onSelectAttempt,
  onBackToHome
}) => {
  const [history, setHistory] = useState<ExamAttempt[]>([]);

  useEffect(() => {
    setHistory(StorageService.getExamHistory());
  }, []);

  const handleClearHistory = () => {
    if (window.confirm('Are you sure you want to permanently clear all stored exam history?')) {
      StorageService.clearExamHistory();
      setHistory([]);
    }
  };

  const handleDeleteAttempt = (e: React.MouseEvent, id: string) => {
    e.stopPropagation();
    if (window.confirm('Are you sure you want to delete / reset this specific exam attempt?')) {
      StorageService.deleteExamAttempt(id);
      setHistory(StorageService.getExamHistory());
    }
  };

  const formatSecs = (secs: number) => {
    const h = Math.floor(secs / 3600);
    const m = Math.floor((secs % 3600) / 60);
    if (h > 0) return `${h}h ${m}m`;
    return `${m}m`;
  };

  // Progression scores (oldest to newest)
  const chronologicalAttempts = [...history].reverse();
  const scoresOverTime = chronologicalAttempts.map((att, idx) => ({
    name: `Mock ${idx + 1}`,
    score: att.result?.overall.scorePercent ?? 0,
    date: new Date(att.completedAt).toLocaleDateString()
  }));

  return (
    <div className="min-h-screen bg-slate-50 py-8 px-4 sm:px-6 lg:px-8 text-slate-900">
      <div className="mx-auto max-w-5xl space-y-6">
        {/* Header Bar */}
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 bg-white p-6 rounded-xl border border-slate-300 shadow-2xs">
          <div className="flex items-center space-x-3">
            <button
              onClick={onBackToHome}
              className="rounded-lg border border-slate-300 bg-white p-2 text-slate-600 hover:bg-slate-50 hover:text-slate-900 transition-colors"
              title="Return Home"
            >
              <ArrowLeft className="w-5 h-5" />
            </button>
            <div>
              <h1 className="text-xl font-bold text-slate-900 sm:text-2xl">
                Exam History & Longitudinal Progress
              </h1>
              <p className="text-xs text-slate-500">
                Track your score improvements, pacing evolution, and topic mastery over time
              </p>
            </div>
          </div>

          {history.length > 0 && (
            <button
              onClick={handleClearHistory}
              className="flex items-center space-x-1.5 rounded-lg border border-rose-200 bg-rose-50 px-3 py-1.5 text-xs font-semibold text-rose-700 hover:bg-rose-100 transition-colors"
            >
              <Trash2 className="w-4 h-4" />
              <span>Clear All History</span>
            </button>
          )}
        </div>

        {history.length === 0 ? (
          <div className="rounded-xl border border-slate-300 bg-white p-12 text-center text-slate-500 shadow-2xs">
            <History className="mx-auto w-12 h-12 text-slate-300 mb-3" />
            <h2 className="text-base font-bold text-slate-800">No Exam Attempts Recorded Yet</h2>
            <p className="text-xs text-slate-500 max-w-md mx-auto mt-1 mb-4">
              Complete your first Full Mock Exam or Practice Set to generate diagnostic analytics and track historical progress.
            </p>
            <button
              onClick={onBackToHome}
              className="rounded-lg bg-blue-600 px-5 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-blue-700"
            >
              Start New Mock Exam
            </button>
          </div>
        ) : (
          <>
            {/* Progress Over Time Line Chart (Prompt #57) */}
            {scoresOverTime.length >= 2 && (
              <div className="rounded-xl border border-slate-300 bg-white p-6 shadow-2xs">
                <div className="flex items-center space-x-2 border-b border-slate-200 pb-3 mb-4">
                  <TrendingUp className="w-5 h-5 text-blue-600" />
                  <h2 className="text-base font-bold text-slate-900">Score Progression Over Time</h2>
                </div>

                <div className="my-4">
                  <div className="flex justify-between items-end h-40 border-b border-slate-200 px-4 pt-4">
                    {scoresOverTime.map((item, idx) => {
                      const heightPct = Math.max(10, Math.min(100, item.score));
                      return (
                        <div key={idx} className="flex flex-col items-center space-y-2 flex-1">
                          <span className="text-xs font-bold font-mono text-blue-600">
                            {item.score}%
                          </span>
                          <div className="w-8 sm:w-12 rounded-t-sm bg-blue-600 transition-all hover:bg-blue-500" style={{ height: `${heightPct}%` }} />
                          <span className="text-[11px] font-semibold text-slate-600 font-sans">
                            {item.name}
                          </span>
                        </div>
                      );
                    })}
                  </div>
                </div>
              </div>
            )}

            {/* Historical Attempts Table (Prompt #56) */}
            <div className="rounded-xl border border-slate-300 bg-white p-6 shadow-2xs">
              <div className="border-b border-slate-200 pb-3 mb-4">
                <h2 className="text-base font-bold text-slate-900">Stored Exam Attempts</h2>
              </div>

              <div className="divide-y divide-slate-200">
                {history.map(attempt => {
                  const result = attempt.result;
                  const dateStr = new Date(attempt.completedAt).toLocaleDateString(undefined, {
                    year: 'numeric',
                    month: 'short',
                    day: 'numeric'
                  });
                  const timeStr = new Date(attempt.completedAt).toLocaleTimeString([], {
                    hour: '2-digit',
                    minute: '2-digit'
                  });

                  return (
                    <div
                      key={attempt.id}
                      onClick={() => onSelectAttempt(attempt)}
                      className="group flex flex-col sm:flex-row sm:items-center sm:justify-between py-4 hover:bg-slate-50 cursor-pointer rounded-lg px-3 transition-colors"
                    >
                      <div className="flex items-center space-x-3.5 mb-2 sm:mb-0">
                        <div className="flex h-10 w-10 items-center justify-center rounded-full bg-blue-100 text-blue-700 font-bold">
                          {result ? `${result.overall.scorePercent}%` : '-'}
                        </div>
                        <div>
                          <div className="text-sm font-bold text-slate-900 group-hover:text-blue-600 transition-colors">
                            {attempt.name || 'CFA Level I Mock Exam'}
                          </div>
                          <div className="flex items-center space-x-2 text-xs text-slate-500">
                            <span className="flex items-center space-x-1">
                              <Calendar className="w-3 h-3" />
                              <span>{dateStr} at {timeStr}</span>
                            </span>
                            <span>•</span>
                            <span className="capitalize font-medium text-slate-600">
                              {attempt.config.mode.replace('_', ' ')}
                            </span>
                          </div>
                        </div>
                      </div>

                      <div className="flex items-center space-x-3 text-xs font-mono">
                        <div className="text-right">
                          <div className="font-bold text-slate-800">
                            {result?.overall.correct} / {result?.overall.total} Correct
                          </div>
                          <div className="text-slate-500 text-[11px]">
                            Time: {formatSecs(result?.overall.timeSpentSec || 0)}
                          </div>
                        </div>

                        {/* Individual Delete / Reset Button */}
                        <button
                          onClick={e => handleDeleteAttempt(e, attempt.id)}
                          className="rounded p-1.5 text-slate-400 hover:bg-rose-50 hover:text-rose-600 transition-colors"
                          title="Delete / Reset Attempt"
                        >
                          <Trash2 className="w-4 h-4" />
                        </button>

                        <ChevronRight className="w-4 h-4 text-slate-400 group-hover:text-blue-600 transition-colors" />
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
};
