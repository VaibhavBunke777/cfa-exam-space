import React, { useMemo } from 'react';
import { ChoiceKey, Question } from '../../types';
import { FormattedText } from './MathRenderer';
import { CheckCircle2, XCircle, Lightbulb, Compass } from 'lucide-react';

interface OptionExplanationReviewProps {
  question: Question;
  userAnswer?: ChoiceKey;
}

interface ParsedOptionData {
  hasParsedOptions: boolean;
  intro: string;
  options: {
    key: ChoiceKey;
    text: string;
    isCorrect: boolean;
    isUserSelection: boolean;
    explanation: string;
  }[];
  footer?: string;
  raw: string;
}

export const parseOptionExplanations = (
  explanation: string,
  choices: { A: string; B: string; C: string },
  correctAnswer: ChoiceKey,
  userAnswer?: ChoiceKey
): ParsedOptionData => {
  if (!explanation) {
    return { hasParsedOptions: false, intro: '', options: [], raw: '' };
  }

  // Regex patterns to identify option markers (e.g. "A. Correct because", "A. Incorrect", "Option A:", "A is correct")
  const regexA = /(?:^|\n)\s*(?:A[.:\)]|Option\s+A[:\.]?|A\s+is\s+(?:correct|incorrect)[,.:]?)\s+/i;
  const regexB = /(?:^|\n)\s*(?:B[.:\)]|Option\s+B[:\.]?|B\s+is\s+(?:correct|incorrect)[,.:]?)\s+/i;
  const regexC = /(?:^|\n)\s*(?:C[.:\)]|Option\s+C[:\.]?|C\s+is\s+(?:correct|incorrect)[,.:]?)\s+/i;

  const matchA = explanation.search(regexA);
  const matchB = explanation.search(regexB);
  const matchC = explanation.search(regexC);

  if (matchA !== -1 && matchB !== -1 && matchC !== -1 && matchA < matchB && matchB < matchC) {
    let intro = explanation.slice(0, matchA).trim();
    intro = intro.replace(/^Solution\s*:?/i, '').trim();

    const rawA = explanation.slice(matchA, matchB).trim();
    const rawB = explanation.slice(matchB, matchC).trim();
    let rawC = explanation.slice(matchC).trim();

    // Strip the option prefix marker from the explanation text
    const cleanPrefix = (str: string) =>
      str.replace(/^(?:[A-C][.:\)]|Option\s+[A-C][:\.]?|[A-C]\s+is\s+(?:correct|incorrect)[,.:]?)\s*/i, '').trim();

    let expA = cleanPrefix(rawA);
    let expB = cleanPrefix(rawB);
    let expC = cleanPrefix(rawC);

    let footer = '';
    // Look for footer tags (e.g. topic name, reading reference, or bullet list at end)
    const footerMatch = expC.search(/\n\s*(?:[A-Z][a-zA-Z\s\-]{4,}(?:\n•|\n\u2022|\s*$)|\u2022|•)/);
    if (footerMatch !== -1) {
      footer = expC.slice(footerMatch).trim().replace(/^[•\u2022\s]+|[•\u2022\s]+$/g, '');
      expC = expC.slice(0, footerMatch).trim();
    }

    return {
      hasParsedOptions: true,
      intro,
      options: [
        {
          key: 'A',
          text: choices.A,
          isCorrect: correctAnswer === 'A',
          isUserSelection: userAnswer === 'A',
          explanation: expA
        },
        {
          key: 'B',
          text: choices.B,
          isCorrect: correctAnswer === 'B',
          isUserSelection: userAnswer === 'B',
          explanation: expB
        },
        {
          key: 'C',
          text: choices.C,
          isCorrect: correctAnswer === 'C',
          isUserSelection: userAnswer === 'C',
          explanation: expC
        }
      ],
      footer,
      raw: explanation
    };
  }

  return {
    hasParsedOptions: false,
    intro: '',
    options: [],
    raw: explanation
  };
};

export const OptionExplanationReview: React.FC<OptionExplanationReviewProps> = ({
  question,
  userAnswer
}) => {
  const parsed = useMemo(() => {
    return parseOptionExplanations(
      question.explanation,
      question.choices,
      question.correctAnswer,
      userAnswer
    );
  }, [question.explanation, question.choices, question.correctAnswer, userAnswer]);

  if (!parsed.hasParsedOptions) {
    return (
      <div className="text-sm sm:text-base text-slate-800 leading-relaxed">
        <FormattedText text={question.explanation} />
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {/* Conceptual Overview / Governing Formula if present */}
      {parsed.intro && (
        <div className="rounded-lg border border-blue-200/80 bg-blue-50/60 p-4 text-slate-800 text-sm sm:text-base shadow-2xs">
          <div className="flex items-center space-x-2 font-bold text-xs uppercase tracking-wider text-blue-900 mb-2">
            <Lightbulb className="w-4 h-4 text-blue-600 shrink-0" />
            <span>Core Concept & Solution Rationale</span>
          </div>
          <FormattedText text={parsed.intro} />
        </div>
      )}

      {/* Option-by-Option Differentiated Breakdown */}
      <div className="space-y-3">
        <div className="flex items-center space-x-2 text-xs font-bold uppercase tracking-wider text-slate-600">
          <Compass className="w-4 h-4 text-slate-500" />
          <span>Option-by-Option Detailed Evaluation</span>
        </div>

        {parsed.options.map(opt => {
          const isCorrect = opt.isCorrect;
          const isUser = opt.isUserSelection;

          return (
            <div
              key={opt.key}
              className={`rounded-xl border p-4 transition-all shadow-2xs ${
                isCorrect
                  ? 'border-emerald-300 bg-emerald-50/70 text-emerald-950'
                  : 'border-slate-200 bg-white text-slate-800'
              }`}
            >
              {/* Header with Option Letter and Correct/Incorrect Badge */}
              <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-200/60 pb-2.5 mb-2.5">
                <div className="flex items-center space-x-2.5">
                  <div
                    className={`flex h-6 w-6 items-center justify-center rounded-full text-xs font-bold font-mono ${
                      isCorrect
                        ? 'bg-emerald-600 text-white shadow-2xs'
                        : 'border border-slate-300 bg-slate-100 text-slate-700'
                    }`}
                  >
                    {opt.key}
                  </div>
                  <span className="font-bold text-sm">
                    Option {opt.key}
                  </span>
                </div>

                <div className="flex items-center space-x-2">
                  {isCorrect ? (
                    <span className="inline-flex items-center space-x-1.5 rounded-full bg-emerald-100 px-2.5 py-0.5 text-xs font-bold text-emerald-800 border border-emerald-300">
                      <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700" />
                      <span>Correct Answer</span>
                    </span>
                  ) : (
                    <span className="inline-flex items-center space-x-1.5 rounded-full bg-rose-50 px-2.5 py-0.5 text-xs font-semibold text-rose-700 border border-rose-200">
                      <XCircle className="w-3.5 h-3.5 text-rose-600" />
                      <span>Incorrect Distractor</span>
                    </span>
                  )}

                  {isUser && (
                    <span
                      className={`inline-flex items-center rounded-full px-2 py-0.5 text-[11px] font-bold ${
                        isCorrect
                          ? 'bg-emerald-200/80 text-emerald-900 border border-emerald-400'
                          : 'bg-rose-100 text-rose-800 border border-rose-300'
                      }`}
                    >
                      Your Selection
                    </span>
                  )}
                </div>
              </div>

              {/* Option Choice Text Preview */}
              <div className="mb-2 text-xs sm:text-sm italic text-slate-600 bg-slate-50/80 border border-slate-200/60 rounded-md px-3 py-1.5">
                <FormattedText text={opt.text} />
              </div>

              {/* Specific Rationale for this Option */}
              <div className="text-sm sm:text-base leading-relaxed text-slate-800 pt-1">
                <FormattedText text={opt.explanation} />
              </div>
            </div>
          );
        })}
      </div>

      {/* Footer / Subtopic tag if present */}
      {parsed.footer && (
        <div className="text-xs text-slate-500 font-medium italic pt-1">
          {parsed.footer}
        </div>
      )}
    </div>
  );
};
