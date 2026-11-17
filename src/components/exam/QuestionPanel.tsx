import React from 'react';
import { ChoiceKey, Question } from '../../types';
import { FormattedText } from '../common/MathRenderer';
import { OptionExplanationReview } from '../common/OptionExplanationReview';
import { DataTable } from '../common/DataTable';
import { FinancialChart } from '../common/FinancialChart';
import { CheckCircle2, XCircle, BookOpen } from 'lucide-react';

interface QuestionPanelProps {
  question: Question;
  questionIndex: number;
  totalQuestions: number;
  selectedAnswer: ChoiceKey | undefined;
  onSelectAnswer: (choice: ChoiceKey) => void;
  instantFeedback?: boolean;
}

export const QuestionPanel: React.FC<QuestionPanelProps> = ({
  question,
  questionIndex,
  totalQuestions,
  selectedAnswer,
  onSelectAnswer,
  instantFeedback = false
}) => {
  const choices: { key: ChoiceKey; text: string }[] = [
    { key: 'A', text: question.choices.A },
    { key: 'B', text: question.choices.B },
    { key: 'C', text: question.choices.C }
  ];

  const hasAnswered = selectedAnswer !== undefined;
  const isCorrect = selectedAnswer === question.correctAnswer;

  return (
    <div className="mx-auto max-w-4xl px-4 py-6 md:px-8">
      {/* Top Metadata Header */}
      <div className="mb-4 flex flex-wrap items-center justify-between gap-2 border-b border-slate-200 pb-3">
        <div className="flex items-center space-x-2">
          <span className="text-base font-bold text-slate-900 font-mono">
            Question {questionIndex + 1}
          </span>
          <span className="text-xs text-slate-400 font-medium font-mono">
            of {totalQuestions}
          </span>
          <span className="rounded bg-slate-100 px-2.5 py-0.5 text-xs font-semibold text-slate-700 border border-slate-200">
            {question.topic}
          </span>
        </div>

        <div className="flex items-center space-x-2">
          {question.subtopic && (
            <span className="hidden text-xs text-slate-500 font-medium sm:inline">
              {question.subtopic}
            </span>
          )}
          <span
            className={`rounded px-2 py-0.5 text-[11px] font-semibold ${
              question.difficulty === 'Easy'
                ? 'bg-emerald-50 text-emerald-700 border border-emerald-200'
                : question.difficulty === 'Hard'
                ? 'bg-purple-50 text-purple-700 border border-purple-200'
                : 'bg-blue-50 text-blue-700 border border-blue-200'
            }`}
          >
            {question.difficulty}
          </span>
        </div>
      </div>

      {/* Main Question Body */}
      <div className="mb-6">
        {question.tableData && question.questionText.includes('[TABLE]') ? (
          (() => {
            const parts = question.questionText.split('[TABLE]');
            const beforeTable = parts[0]?.trim();
            const afterTable = parts.slice(1).join('[TABLE]').trim();

            return (
              <div className="space-y-4">
                {beforeTable && (
                  <div className="text-base font-normal text-slate-900 leading-relaxed sm:text-lg">
                    <FormattedText text={beforeTable} />
                  </div>
                )}
                <div className="my-4">
                  <DataTable tableData={question.tableData} />
                </div>
                {afterTable && (
                  <div className="text-base font-normal text-slate-900 leading-relaxed sm:text-lg">
                    <FormattedText text={afterTable} />
                  </div>
                )}
              </div>
            );
          })()
        ) : (
          <>
            <div className="text-base font-normal text-slate-900 leading-relaxed sm:text-lg">
              <FormattedText text={question.questionText} />
            </div>

            {/* Render Table Data if present without [TABLE] tag */}
            {question.tableData && (
              <div className="my-4">
                <DataTable tableData={question.tableData} />
              </div>
            )}
          </>
        )}

        {/* Render Chart Data if present */}
        {question.chartData && (
          <div className="my-4">
            <FinancialChart chartData={question.chartData} />
          </div>
        )}
      </div>

      {/* Answer Choices List (A, B, C) */}
      <div className="space-y-3" role="radiogroup" aria-label="Answer Choices">
        {choices.map(choice => {
          const isSelected = selectedAnswer === choice.key;
          const showChoiceCorrect = instantFeedback && hasAnswered && choice.key === question.correctAnswer;
          const showChoiceIncorrect = instantFeedback && hasAnswered && isSelected && !isCorrect;

          return (
            <label
              key={choice.key}
              onClick={() => onSelectAnswer(choice.key)}
              className={`flex cursor-pointer items-start space-x-3.5 rounded-lg border p-4 transition-all ${
                showChoiceCorrect
                  ? 'border-emerald-500 bg-emerald-50/70 text-emerald-950 ring-1 ring-emerald-500'
                  : showChoiceIncorrect
                  ? 'border-red-500 bg-red-50/70 text-red-950 ring-1 ring-red-500'
                  : isSelected
                  ? 'border-blue-600 bg-blue-50/60 text-slate-900 ring-1 ring-blue-600 shadow-xs'
                  : 'border-slate-300 bg-white text-slate-800 hover:border-slate-400 hover:bg-slate-50/50'
              }`}
            >
              {/* Radio Indicator Button */}
              <div className="flex pt-0.5 items-center">
                <div
                  className={`flex h-5 w-5 items-center justify-center rounded-full border text-xs font-bold font-mono transition-colors ${
                    showChoiceCorrect
                      ? 'border-emerald-600 bg-emerald-600 text-white'
                      : showChoiceIncorrect
                      ? 'border-red-600 bg-red-600 text-white'
                      : isSelected
                      ? 'border-blue-600 bg-blue-600 text-white'
                      : 'border-slate-400 bg-white text-slate-600'
                  }`}
                >
                  {choice.key}
                </div>
              </div>

              {/* Choice Content Text */}
              <div className="flex-1 text-sm font-medium leading-relaxed sm:text-base">
                <FormattedText text={choice.text} />
              </div>

              {/* Instant feedback icon badge */}
              {instantFeedback && hasAnswered && (
                <div>
                  {showChoiceCorrect && (
                    <CheckCircle2 className="w-5 h-5 text-emerald-600 shrink-0" />
                  )}
                  {showChoiceIncorrect && (
                    <XCircle className="w-5 h-5 text-red-600 shrink-0" />
                  )}
                </div>
              )}
            </label>
          );
        })}
      </div>

      {/* Instant Feedback Panel (Practice Mode Only) */}
      {instantFeedback && hasAnswered && (
        <div className={`mt-6 rounded-lg border p-4 text-sm leading-relaxed ${
          isCorrect ? 'border-emerald-300 bg-emerald-50 text-emerald-950' : 'border-amber-300 bg-amber-50 text-amber-950'
        }`}>
          <div className="flex items-center space-x-2 font-bold mb-2">
            {isCorrect ? (
              <CheckCircle2 className="w-5 h-5 text-emerald-600" />
            ) : (
              <XCircle className="w-5 h-5 text-red-600" />
            )}
            <span>
              {isCorrect ? 'Correct!' : `Incorrect. Correct answer is Option ${question.correctAnswer}.`}
            </span>
          </div>
          <div className="border-t border-slate-200/60 pt-2 text-slate-800">
            <div className="text-xs font-bold uppercase tracking-wider text-slate-600 mb-1 flex items-center space-x-1">
              <BookOpen className="w-3.5 h-3.5" />
              <span>Explanation & Method</span>
            </div>
            <OptionExplanationReview question={question} userAnswer={selectedAnswer} />
          </div>
        </div>
      )}
    </div>
  );
};
