import React, { useMemo } from 'react';
import katex from 'katex';

interface MathRendererProps {
  content: string;
  block?: boolean;
  className?: string;
}

export const MathRenderer: React.FC<MathRendererProps> = ({
  content,
  block = false,
  className = ''
}) => {
  const html = useMemo(() => {
    try {
      return katex.renderToString(content, {
        displayMode: block,
        throwOnError: false,
        output: 'htmlAndMathml'
      });
    } catch (e) {
      console.warn('KaTeX render error for:', content, e);
      return content;
    }
  }, [content, block]);

  return (
    <span
      className={`inline-math ${className}`}
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
};
import { QuestionTableData } from '../../types';
import { DataTable } from './DataTable';

interface FormattedTextProps {
  text: string;
  className?: string;
  tableData?: QuestionTableData;
}

type ContentSegment =
  | { type: 'text'; content: string }
  | { type: 'bold'; content: string }
  | { type: 'inline_math'; content: string }
  | { type: 'block_math'; content: string }
  | { type: 'table'; table: QuestionTableData };

/**
 * Parses markdown table lines into a structured QuestionTableData object.
 */
function parseMarkdownTableLines(lines: string[]): QuestionTableData | null {
  if (lines.length < 2) return null;

  const parseRow = (line: string): string[] => {
    let raw = line.trim();
    if (raw.startsWith('|')) raw = raw.slice(1);
    if (raw.endsWith('|')) raw = raw.slice(0, -1);
    return raw.split('|').map(c => c.trim());
  };

  const headers = parseRow(lines[0]);
  const sep = parseRow(lines[1]);
  const alignments = sep.map((s): 'left' | 'center' | 'right' => {
    const trimmed = s.trim();
    const left = trimmed.startsWith(':');
    const right = trimmed.endsWith(':');
    if (left && right) return 'center';
    if (right) return 'right';
    return 'left';
  });

  const rows = lines.slice(2).map(parseRow);
  return { headers, rows, alignments };
}

/**
 * Splits text into blocks of markdown tables and non-table text.
 */
function extractBlocks(text: string): { isTable: boolean; lines: string[]; content?: string }[] {
  const lines = text.split('\n');
  const blocks: { isTable: boolean; lines: string[]; content?: string }[] = [];
  let currentLines: string[] = [];
  let inTable = false;
  let tableLines: string[] = [];

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    const isTableLine = /^\s*\|.*\|\s*$/.test(line);

    if (isTableLine) {
      if (!inTable) {
        const nextLine = lines[i + 1];
        if (nextLine && /^\s*\|?(\s*:?-+:?\s*\|)+\s*$/.test(nextLine)) {
          if (currentLines.length > 0) {
            blocks.push({ isTable: false, lines: [], content: currentLines.join('\n') });
            currentLines = [];
          }
          inTable = true;
          tableLines = [line];
        } else {
          currentLines.push(line);
        }
      } else {
        tableLines.push(line);
      }
    } else {
      if (inTable) {
        blocks.push({ isTable: true, lines: tableLines });
        tableLines = [];
        inTable = false;
      }
      currentLines.push(line);
    }
  }

  if (inTable && tableLines.length > 0) {
    blocks.push({ isTable: true, lines: tableLines });
  }
  if (currentLines.length > 0) {
    blocks.push({ isTable: false, lines: [], content: currentLines.join('\n') });
  }

  return blocks;
}

/**
 * Text renderer that parses KaTeX math ($...$, $$...$$), bold (**...**), and markdown tables
 */
export const FormattedText: React.FC<FormattedTextProps> = ({
  text,
  className = '',
  tableData
}) => {
  const segments = useMemo(() => {
    if (!text) {
      return tableData ? [{ type: 'table' as const, table: tableData }] : [];
    }

    const result: ContentSegment[] = [];

    // Helper to process non-table text chunks
    const processTextChunk = (rawChunk: string) => {
      // Split by block math: $$ ... $$
      const blockRegex = /\$\$([\s\S]*?)\$\$/g;
      let lastBlockIdx = 0;
      let blockMatch: RegExpExecArray | null;

      while ((blockMatch = blockRegex.exec(rawChunk)) !== null) {
        if (blockMatch.index > lastBlockIdx) {
          parseInlineAndBold(rawChunk.substring(lastBlockIdx, blockMatch.index), result);
        }
        result.push({ type: 'block_math', content: blockMatch[1] });
        lastBlockIdx = blockRegex.lastIndex;
      }

      if (lastBlockIdx < rawChunk.length) {
        parseInlineAndBold(rawChunk.substring(lastBlockIdx), result);
      }
    };

    // 1. Handle explicit [TABLE] placeholder if tableData is provided
    let textToProcess = text;
    let explicitTableInserted = false;

    if (tableData && textToProcess.includes('[TABLE]')) {
      const parts = textToProcess.split('[TABLE]');
      for (let p = 0; p < parts.length; p++) {
        const partText = parts[p];
        if (partText) {
          const blocks = extractBlocks(partText);
          for (const b of blocks) {
            if (b.isTable) {
              const parsed = parseMarkdownTableLines(b.lines);
              if (parsed) {
                result.push({ type: 'table', table: parsed });
              } else {
                processTextChunk(b.lines.join('\n'));
              }
            } else if (b.content) {
              processTextChunk(b.content);
            }
          }
        }
        if (p < parts.length - 1) {
          result.push({ type: 'table', table: tableData });
          explicitTableInserted = true;
        }
      }
    } else {
      // No [TABLE] tag: extract markdown tables and normal text
      const blocks = extractBlocks(textToProcess);
      for (const b of blocks) {
        if (b.isTable) {
          const parsed = parseMarkdownTableLines(b.lines);
          if (parsed) {
            result.push({ type: 'table', table: parsed });
          } else {
            processTextChunk(b.lines.join('\n'));
          }
        } else if (b.content) {
          processTextChunk(b.content);
        }
      }

      // If tableData was provided but no [TABLE] placeholder was found, append it at the end
      if (tableData && !explicitTableInserted) {
        result.push({ type: 'table', table: tableData });
      }
    }

    return result;
  }, [text, tableData]);

  return (
    <div className={`whitespace-pre-line leading-relaxed ${className}`}>
      {segments.map((part, index) => {
        if (part.type === 'table') {
          return <DataTable key={index} tableData={part.table} />;
        }
        if (part.type === 'block_math') {
          return (
            <div key={index} className="my-3 overflow-x-auto py-1 text-center">
              <MathRenderer content={part.content} block={true} />
            </div>
          );
        }
        if (part.type === 'inline_math') {
          return <MathRenderer key={index} content={part.content} block={false} />;
        }
        if (part.type === 'bold') {
          return <strong key={index} className="font-semibold text-slate-900">{part.content}</strong>;
        }
        return <span key={index}>{part.content}</span>;
      })}
    </div>
  );
};

function isLegitimateInlineMath(content: string): boolean {
  if (!content || content.length < 1) return false;
  if (content.includes('\n')) return false;
  if (content.startsWith(' ') || content.endsWith(' ')) return false;

  // LaTeX backslash macros
  if (/\\[a-zA-Z]+/.test(content)) return true;

  // Math operators and variables
  if (/[\^_{}=<>]/.test(content)) return true;

  // Disallow English sentence words that indicate plain text rather than math formulas
  const commonWords = /\b(each|paid|supplier|retailer|shares?|million|billion|free|shipping|average|per|estimates|chair|because|statement|company|portfolio|assets?|liabilities|income|costs?|return|investor)\b/i;
  if (commonWords.test(content)) return false;

  // Pure currency numbers
  if (/^\d+(?:,\d{3})*(?:\.\d+)?$/.test(content.trim())) return false;

  // Short algebraic expressions
  if (/^[A-Za-z0-9\(\)\+\-\*\/\s\.,]+$/.test(content) && !/\b[a-zA-Z]{4,}\b/.test(content)) {
    return /[\+\-\*\/]/.test(content) || /^[A-Z]\([A-Za-z]+\)$/.test(content.trim());
  }

  return false;
}

function parseInlineAndBold(raw: string, segments: ContentSegment[]) {
  // Regex to match inline math ($...$) OR bold (**...**)
  const tokenRegex = /(\$[^\$\n]+?\$|\*\*[^*]+?\*\*)/g;
  let lastIdx = 0;
  let match: RegExpExecArray | null;

  while ((match = tokenRegex.exec(raw)) !== null) {
    if (match.index > lastIdx) {
      segments.push({ type: 'text', content: raw.substring(lastIdx, match.index) });
    }

    const token = match[1];
    if (token.startsWith('$') && token.endsWith('$')) {
      const inner = token.slice(1, -1);
      if (isLegitimateInlineMath(inner)) {
        segments.push({ type: 'inline_math', content: inner });
      } else {
        segments.push({ type: 'text', content: token });
      }
    } else if (token.startsWith('**') && token.endsWith('**')) {
      segments.push({ type: 'bold', content: token.slice(2, -2) });
    }

    lastIdx = tokenRegex.lastIndex;
  }

  if (lastIdx < raw.length) {
    segments.push({ type: 'text', content: raw.substring(lastIdx) });
  }
}

