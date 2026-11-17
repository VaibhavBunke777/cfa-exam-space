import React from 'react';
import { QuestionChartData } from '../../types';

interface FinancialChartProps {
  chartData: QuestionChartData;
  className?: string;
}

export const FinancialChart: React.FC<FinancialChartProps> = ({ chartData, className = '' }) => {
  const width = 520;
  const height = 240;
  const padding = { top: 30, right: 30, bottom: 40, left: 50 };

  const innerWidth = width - padding.left - padding.right;
  const innerHeight = height - padding.top - padding.bottom;

  // Extract values
  const allValues = chartData.datasets.flatMap(d => d.values);
  const minVal = Math.min(0, ...allValues);
  const maxVal = Math.max(...allValues, 1);
  const valRange = maxVal - minVal || 1;

  const getY = (val: number) => {
    return padding.top + innerHeight - ((val - minVal) / valRange) * innerHeight;
  };

  const getX = (index: number) => {
    if (chartData.labels.length <= 1) return padding.left + innerWidth / 2;
    return padding.left + (index / (chartData.labels.length - 1)) * innerWidth;
  };

  const zeroY = getY(0);

  return (
    <div className={`my-4 overflow-hidden rounded border border-slate-300 bg-white p-4 shadow-xs ${className}`}>
      <div className="mb-2 text-center text-xs font-bold uppercase tracking-wider text-slate-700">
        {chartData.title}
      </div>

      <div className="flex justify-center">
        <svg viewBox={`0 0 ${width} ${height}`} className="w-full max-w-[520px] h-auto overflow-visible">
          {/* Grid lines */}
          <line
            x1={padding.left}
            y1={padding.top}
            x2={padding.left + innerWidth}
            y2={padding.top}
            stroke="#e2e8f0"
            strokeDasharray="3 3"
          />
          <line
            x1={padding.left}
            y1={padding.top + innerHeight / 2}
            x2={padding.left + innerWidth}
            y2={padding.top + innerHeight / 2}
            stroke="#e2e8f0"
            strokeDasharray="3 3"
          />
          <line
            x1={padding.left}
            y1={padding.top + innerHeight}
            x2={padding.left + innerWidth}
            y2={padding.top + innerHeight}
            stroke="#cbd5e1"
            strokeWidth="1.5"
          />

          {/* Zero baseline if in range */}
          {minVal < 0 && maxVal > 0 && (
            <line
              x1={padding.left}
              y1={zeroY}
              x2={padding.left + innerWidth}
              y2={zeroY}
              stroke="#94a3b8"
              strokeWidth="1.5"
              strokeDasharray="4 2"
            />
          )}

          {/* Y Axis Labels */}
          <text x={padding.left - 8} y={padding.top + 4} textAnchor="end" className="text-[10px] fill-slate-500 font-mono">
            {maxVal.toFixed(1)}
          </text>
          {minVal < 0 && (
            <text x={padding.left - 8} y={zeroY + 3} textAnchor="end" className="text-[10px] fill-slate-500 font-mono">
              0.0
            </text>
          )}
          <text x={padding.left - 8} y={padding.top + innerHeight} textAnchor="end" className="text-[10px] fill-slate-500 font-mono">
            {minVal.toFixed(1)}
          </text>

          {/* Datasets / Curves */}
          {chartData.datasets.map((dataset, dIdx) => {
            const color = dataset.color || '#2563eb';
            const points = dataset.values.map((v, i) => `${getX(i)},${getY(v)}`).join(' ');

            return (
              <g key={dIdx}>
                <polyline
                  fill="none"
                  stroke={color}
                  strokeWidth="2.5"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  points={points}
                />
                {dataset.values.map((v, i) => (
                  <g key={i}>
                    <circle
                      cx={getX(i)}
                      cy={getY(v)}
                      r="4"
                      fill={color}
                      stroke="#ffffff"
                      strokeWidth="2"
                    />
                    <text
                      x={getX(i)}
                      y={getY(v) - 8}
                      textAnchor="middle"
                      className="text-[10px] font-bold font-mono"
                      fill={color}
                    >
                      {v.toFixed(1)}
                    </text>
                  </g>
                ))}
              </g>
            );
          })}

          {/* X Axis Labels */}
          {chartData.labels.map((label, idx) => (
            <text
              key={idx}
              x={getX(idx)}
              y={height - 12}
              textAnchor="middle"
              className="text-[11px] font-medium fill-slate-700"
            >
              {label}
            </text>
          ))}

          {/* Axis Titles */}
          {chartData.yLabel && (
            <text
              x={-height / 2}
              y={14}
              transform="rotate(-90)"
              textAnchor="middle"
              className="text-[10px] uppercase font-semibold fill-slate-500"
            >
              {chartData.yLabel}
            </text>
          )}
          {chartData.xLabel && (
            <text
              x={padding.left + innerWidth / 2}
              y={height - 2}
              textAnchor="middle"
              className="text-[10px] uppercase font-semibold fill-slate-500"
            >
              {chartData.xLabel}
            </text>
          )}
        </svg>
      </div>
    </div>
  );
};
