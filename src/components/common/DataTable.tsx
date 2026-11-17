import React from 'react';
import katex from 'katex';
import { QuestionTableData } from '../../types';

interface DataTableProps {
  tableData: QuestionTableData;
  className?: string;
}

/**
 * Helper to render cell or header text with KaTeX math ($...$) and bolding (**...**)
 */
const TableCellContent: React.FC<{ content: string | number }> = ({ content }) => {
  if (typeof content === 'number') {
    return <span>{content}</span>;
  }

  const str = String(content);

  // If no math or markdown formatting, render plain string
  if (!str.includes('$') && !str.includes('**')) {
    return <span>{str}</span>;
  }

  // Parse inline math ($...$) and bold (**...**)
  const parts: React.ReactNode[] = [];
  const regex = /(\$\$[\s\S]*?\$\$|\$[^\$]+?\$|\*\*[^*]+?\*\*)/g;
  let lastIdx = 0;
  let match: RegExpExecArray | null;

  while ((match = regex.exec(str)) !== null) {
    if (match.index > lastIdx) {
      parts.push(str.substring(lastIdx, match.index));
    }

    const token = match[1];
    if (token.startsWith('$$') && token.endsWith('$$')) {
      const math = token.slice(2, -2);
      try {
        const html = katex.renderToString(math, { displayMode: false, throwOnError: false });
        parts.push(<span key={match.index} dangerouslySetInnerHTML={{ __html: html }} />);
      } catch {
        parts.push(token);
      }
    } else if (token.startsWith('$') && token.endsWith('$')) {
      const math = token.slice(1, -1);
      try {
        const html = katex.renderToString(math, { displayMode: false, throwOnError: false });
        parts.push(<span key={match.index} dangerouslySetInnerHTML={{ __html: html }} />);
      } catch {
        parts.push(token);
      }
    } else if (token.startsWith('**') && token.endsWith('**')) {
      parts.push(<strong key={match.index}>{token.slice(2, -2)}</strong>);
    }

    lastIdx = regex.lastIndex;
  }

  if (lastIdx < str.length) {
    parts.push(str.substring(lastIdx));
  }

  return <>{parts}</>;
};

export const DataTable: React.FC<DataTableProps> = ({ tableData, className = '' }) => {
  const getAlignment = (cellIdx: number, val: string | number): string => {
    if (tableData.alignments && tableData.alignments[cellIdx]) {
      const align = tableData.alignments[cellIdx];
      if (align === 'center') return 'text-center';
      if (align === 'right') return 'text-right font-mono';
      return 'text-left';
    }
    if (cellIdx === 0) return 'text-left font-medium text-slate-900';

    // Auto-detect numeric / percentage / currency
    const str = String(val).trim();
    const isNumeric = /^[\$€£¥\+\-]?\s*[\d,\.]+\s*[%MKmkbB]?$/.test(str) || str === '—' || str === '-';
    return isNumeric ? 'text-right font-mono text-slate-800' : 'text-left text-slate-800';
  };

  const getHeaderAlignment = (cellIdx: number): string => {
    if (tableData.alignments && tableData.alignments[cellIdx]) {
      const align = tableData.alignments[cellIdx];
      if (align === 'center') return 'text-center';
      if (align === 'right') return 'text-right font-medium';
      return 'text-left font-semibold';
    }
    return cellIdx === 0 ? 'text-left font-semibold text-slate-800' : 'text-right font-medium text-slate-700';
  };

  return (
    <div className={`my-4 overflow-hidden rounded-lg border border-slate-200 bg-white shadow-xs ${className}`}>
      {tableData.caption && (
        <div className="border-b border-slate-200 bg-slate-50/80 px-4 py-2.5 text-xs font-semibold text-slate-700 uppercase tracking-wider flex items-center justify-between">
          <span>{tableData.caption}</span>
          <span className="text-[10px] font-medium text-slate-600 bg-slate-200/70 px-2 py-0.5 rounded">Exhibit / Table</span>
        </div>
      )}
      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm text-slate-800 border-collapse">
          <thead className="border-b border-slate-200 bg-slate-100/75 text-xs font-semibold text-slate-700">
            <tr>
              {tableData.headers.map((header, idx) => (
                <th
                  key={idx}
                  className={`px-4 py-2.5 whitespace-nowrap ${getHeaderAlignment(idx)}`}
                >
                  <TableCellContent content={header} />
                </th>
              ))}
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {tableData.rows.map((row, rowIdx) => (
              <tr
                key={rowIdx}
                className={rowIdx % 2 === 0 ? 'bg-white hover:bg-slate-50/75 transition-colors' : 'bg-slate-50/40 hover:bg-slate-50 transition-colors'}
              >
                {row.map((cell, cellIdx) => (
                  <td
                    key={cellIdx}
                    className={`px-4 py-2.5 text-xs ${getAlignment(cellIdx, cell)}`}
                  >
                    <TableCellContent content={cell} />
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

