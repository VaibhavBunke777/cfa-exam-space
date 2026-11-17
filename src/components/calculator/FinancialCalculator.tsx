import React, { useState, useEffect, useCallback, useRef } from 'react';
import { X, RotateCcw, Move } from 'lucide-react';
import { TVMEngine } from '../../services/tvmEngine';
import { TVMState } from '../../types';

interface FinancialCalculatorProps {
  isOpen: boolean;
  onClose: () => void;
}

export const FinancialCalculator: React.FC<FinancialCalculatorProps> = ({ isOpen, onClose }) => {
  // Calculator display & basic operation state
  const [display, setDisplay] = useState<string>('0');
  const [prevValue, setPrevValue] = useState<number | null>(null);
  const [operation, setOperation] = useState<string | null>(null);
  const [waitingForOperand, setWaitingForOperand] = useState<boolean>(false);
  const [historyText, setHistoryText] = useState<string>('');

  // TVM Registers
  const [tvmState, setTvmState] = useState<TVMState>({
    n: null,
    iY: null,
    pv: null,
    pmt: null,
    fv: null,
    mode: 'END',
    pY: 1,
    cY: 1
  });
  const [cptActive, setCptActive] = useState<boolean>(false);
  const [activeTab, setActiveTab] = useState<'STANDARD' | 'TVM' | 'CASHFLOW'>('TVM');

  // Cash Flow Mode
  const [cashFlows, setCashFlows] = useState<{ id: string; cf: number; freq: number }[]>([
    { id: 'cf0', cf: -1000, freq: 1 },
    { id: 'cf1', cf: 300, freq: 1 },
    { id: 'cf2', cf: 400, freq: 1 },
    { id: 'cf3', cf: 400, freq: 1 },
    { id: 'cf4', cf: 300, freq: 1 }
  ]);
  const [cfDiscountRate, setCfDiscountRate] = useState<number>(10);
  const [cfResultNpv, setCfResultNpv] = useState<number | null>(null);
  const [cfResultIrr, setCfResultIrr] = useState<number | null>(null);

  // Draggable window state
  const [position, setPosition] = useState<{ x: number; y: number }>({ x: 40, y: 70 });
  const isDragging = useRef<boolean>(false);
  const dragStart = useRef<{ x: number; y: number }>({ x: 0, y: 0 });

  const handleMouseDown = (e: React.MouseEvent) => {
    if ((e.target as HTMLElement).closest('.drag-handle')) {
      isDragging.current = true;
      dragStart.current = {
        x: e.clientX - position.x,
        y: e.clientY - position.y
      };
    }
  };

  useEffect(() => {
    const handleMouseMove = (e: MouseEvent) => {
      if (isDragging.current) {
        setPosition({
          x: Math.max(10, Math.min(window.innerWidth - 380, e.clientX - dragStart.current.x)),
          y: Math.max(10, Math.min(window.innerHeight - 500, e.clientY - dragStart.current.y))
        });
      }
    };

    const handleMouseUp = () => {
      isDragging.current = false;
    };

    if (isOpen) {
      window.addEventListener('mousemove', handleMouseMove);
      window.addEventListener('mouseup', handleMouseUp);
    }
    return () => {
      window.removeEventListener('mousemove', handleMouseMove);
      window.removeEventListener('mouseup', handleMouseUp);
    };
  }, [isOpen]);

  // Standard arithmetic handlers
  const inputDigit = useCallback((digit: string) => {
    if (waitingForOperand) {
      setDisplay(digit);
      setWaitingForOperand(false);
    } else {
      setDisplay(display === '0' ? digit : display + digit);
    }
  }, [display, waitingForOperand]);

  const inputDecimal = useCallback(() => {
    if (waitingForOperand) {
      setDisplay('0.');
      setWaitingForOperand(false);
      return;
    }
    if (!display.includes('.')) {
      setDisplay(display + '.');
    }
  }, [display, waitingForOperand]);

  const clearAll = useCallback(() => {
    setDisplay('0');
    setPrevValue(null);
    setOperation(null);
    setWaitingForOperand(false);
    setHistoryText('');
    setCptActive(false);
  }, []);

  const clearEntry = useCallback(() => {
    setDisplay('0');
  }, []);

  const backspace = useCallback(() => {
    if (waitingForOperand) return;
    if (display.length > 1) {
      setDisplay(display.slice(0, -1));
    } else {
      setDisplay('0');
    }
  }, [display, waitingForOperand]);

  const toggleSign = useCallback(() => {
    const val = parseFloat(display);
    if (!isNaN(val)) {
      setDisplay((val * -1).toString());
    }
  }, [display]);

  const performOperation = useCallback((nextOp: string) => {
    const inputValue = parseFloat(display);

    if (prevValue === null) {
      setPrevValue(inputValue);
      setHistoryText(`${inputValue} ${nextOp}`);
    } else if (operation) {
      const currentValue = prevValue;
      let result = 0;

      switch (operation) {
        case '+':
          result = currentValue + inputValue;
          break;
        case '-':
          result = currentValue - inputValue;
          break;
        case '×':
        case '*':
          result = currentValue * inputValue;
          break;
        case '÷':
        case '/':
          result = inputValue === 0 ? 0 : currentValue / inputValue;
          break;
        case 'y^x':
          result = Math.pow(currentValue, inputValue);
          break;
        default:
          result = inputValue;
      }

      setPrevValue(result);
      setDisplay(String(Math.round(result * 100000000) / 100000000));
      setHistoryText(`${result} ${nextOp}`);
    }

    setWaitingForOperand(true);
    setOperation(nextOp);
  }, [display, prevValue, operation]);

  const handleEquals = useCallback(() => {
    if (prevValue === null || operation === null) return;
    const inputValue = parseFloat(display);
    let result = 0;

    switch (operation) {
      case '+':
        result = prevValue + inputValue;
        break;
      case '-':
        result = prevValue - inputValue;
        break;
      case '×':
      case '*':
        result = prevValue * inputValue;
        break;
      case '÷':
      case '/':
        result = inputValue === 0 ? 0 : prevValue / inputValue;
        break;
      case 'y^x':
        result = Math.pow(prevValue, inputValue);
        break;
      default:
        result = inputValue;
    }

    setDisplay(String(Math.round(result * 100000000) / 100000000));
    setHistoryText(`${prevValue} ${operation} ${inputValue} =`);
    setPrevValue(null);
    setOperation(null);
    setWaitingForOperand(true);
  }, [display, prevValue, operation]);

  const executeMathFunc = (type: 'sqrt' | 'sq' | 'inv' | 'ln' | 'exp' | 'pct') => {
    const val = parseFloat(display);
    if (isNaN(val)) return;
    let res = 0;
    switch (type) {
      case 'sqrt':
        res = Math.sqrt(val);
        break;
      case 'sq':
        res = val * val;
        break;
      case 'inv':
        res = val !== 0 ? 1 / val : 0;
        break;
      case 'ln':
        res = val > 0 ? Math.log(val) : 0;
        break;
      case 'exp':
        res = Math.exp(val);
        break;
      case 'pct':
        res = val / 100;
        break;
    }
    setDisplay(String(Math.round(res * 100000000) / 100000000));
    setWaitingForOperand(true);
  };

  // TVM Actions
  const handleTVMRegister = (reg: 'n' | 'iY' | 'pv' | 'pmt' | 'fv') => {
    const currentVal = parseFloat(display);

    if (cptActive) {
      // Compute requested register
      try {
        let computed = 0;
        const n = tvmState.n ?? 0;
        const iY = tvmState.iY ?? 0;
        const pv = tvmState.pv ?? 0;
        const pmt = tvmState.pmt ?? 0;
        const fv = tvmState.fv ?? 0;
        const mode = tvmState.mode;

        if (reg === 'fv') {
          computed = TVMEngine.computeFV(n, iY, pv, pmt, mode);
        } else if (reg === 'pv') {
          computed = TVMEngine.computePV(n, iY, pmt, fv, mode);
        } else if (reg === 'pmt') {
          computed = TVMEngine.computePMT(n, iY, pv, fv, mode);
        } else if (reg === 'n') {
          computed = TVMEngine.computeN(iY, pv, pmt, fv, mode);
        } else if (reg === 'iY') {
          computed = TVMEngine.computeIY(n, pv, pmt, fv, mode);
        }

        const rounded = Math.round(computed * 10000) / 10000;
        setDisplay(rounded.toString());
        setTvmState(prev => ({ ...prev, [reg]: rounded }));
        setHistoryText(`CPT ${reg.toUpperCase()} = ${rounded}`);
      } catch (err: any) {
        setDisplay('Error');
        setHistoryText(`Error computing ${reg.toUpperCase()}`);
      }
      setCptActive(false);
      setWaitingForOperand(true);
    } else {
      // Store into register
      setTvmState(prev => ({ ...prev, [reg]: currentVal }));
      setHistoryText(`${reg.toUpperCase()} = ${currentVal}`);
      setWaitingForOperand(true);
    }
  };

  const clearTVM = () => {
    setTvmState({
      n: null,
      iY: null,
      pv: null,
      pmt: null,
      fv: null,
      mode: 'END',
      pY: 1,
      cY: 1
    });
    setHistoryText('TVM Cleared');
  };

  const toggleTVMMode = () => {
    setTvmState(prev => ({
      ...prev,
      mode: prev.mode === 'END' ? 'BGN' : 'END'
    }));
  };

  // Keyboard shortcut listener when calculator is open
  useEffect(() => {
    if (!isOpen) return;

    const handleKeyDown = (e: KeyboardEvent) => {
      // Avoid intercepting if typing inside an actual input/textarea
      if (['INPUT', 'TEXTAREA'].includes((e.target as HTMLElement).tagName)) {
        return;
      }

      if (e.key >= '0' && e.key <= '9') {
        inputDigit(e.key);
      } else if (e.key === '.') {
        inputDecimal();
      } else if (e.key === '+') {
        performOperation('+');
      } else if (e.key === '-') {
        performOperation('-');
      } else if (e.key === '*' || e.key === 'x') {
        performOperation('×');
      } else if (e.key === '/') {
        performOperation('÷');
      } else if (e.key === 'Enter' || e.key === '=') {
        handleEquals();
      } else if (e.key === 'Backspace') {
        backspace();
      } else if (e.key === 'Escape') {
        onClose();
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, inputDigit, inputDecimal, performOperation, handleEquals, backspace, onClose]);

  if (!isOpen) return null;

  return (
    <div
      style={{ left: `${position.x}px`, top: `${position.y}px` }}
      className="fixed z-50 w-84 rounded-lg border border-slate-700 bg-slate-900 shadow-2xl text-slate-100 font-sans select-none overflow-hidden"
    >
      {/* Top Drag Handle Header */}
      <div
        onMouseDown={handleMouseDown}
        className="drag-handle flex items-center justify-between bg-slate-800 px-3 py-2 cursor-grab active:cursor-grabbing border-b border-slate-700 text-xs font-semibold text-slate-300"
      >
        <div className="flex items-center space-x-1.5">
          <Move className="w-3.5 h-3.5 text-slate-400" />
          <span>BA II Plus Financial Calculator</span>
        </div>
        <div className="flex items-center space-x-1">
          <button
            onClick={onClose}
            className="rounded p-1 text-slate-400 hover:bg-slate-700 hover:text-white transition-colors"
            title="Close (Esc)"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Mode Tabs */}
      <div className="grid grid-cols-3 bg-slate-950 p-1 gap-1 text-[11px] font-semibold border-b border-slate-800">
        <button
          onClick={() => setActiveTab('TVM')}
          className={`py-1 rounded text-center transition-colors ${
            activeTab === 'TVM' ? 'bg-blue-600 text-white shadow-xs' : 'text-slate-400 hover:text-slate-200'
          }`}
        >
          TVM Financial
        </button>
        <button
          onClick={() => setActiveTab('STANDARD')}
          className={`py-1 rounded text-center transition-colors ${
            activeTab === 'STANDARD' ? 'bg-blue-600 text-white shadow-xs' : 'text-slate-400 hover:text-slate-200'
          }`}
        >
          Arithmetic
        </button>
        <button
          onClick={() => setActiveTab('CASHFLOW')}
          className={`py-1 rounded text-center transition-colors ${
            activeTab === 'CASHFLOW' ? 'bg-blue-600 text-white shadow-xs' : 'text-slate-400 hover:text-slate-200'
          }`}
        >
          Cash Flow (CF)
        </button>
      </div>

      {/* Main LCD Display */}
      <div className="bg-emerald-950/80 border-b border-slate-700 p-3 text-right font-mono">
        <div className="flex justify-between items-center text-[10px] text-emerald-400/80 mb-0.5 h-4">
          <span className="font-bold">{tvmState.mode === 'BGN' ? 'BGN' : 'END'}</span>
          <span className="text-[9px] font-sans truncate">{historyText}</span>
          <span>{cptActive ? 'CPT' : ''}</span>
        </div>
        <div className="text-2xl font-bold tracking-wider text-emerald-300 truncate overflow-hidden">
          {display}
        </div>
      </div>

      {/* TVM Registers Status Bar */}
      {activeTab === 'TVM' && (
        <div className="grid grid-cols-5 gap-1 bg-slate-950 px-2 py-1.5 text-[10px] font-mono text-center border-b border-slate-800 text-slate-400">
          <div>
            <div className="text-[9px] text-slate-500 font-sans">N</div>
            <div className="font-semibold text-slate-200 truncate">{tvmState.n !== null ? tvmState.n : '-'}</div>
          </div>
          <div>
            <div className="text-[9px] text-slate-500 font-sans">I/Y</div>
            <div className="font-semibold text-slate-200 truncate">{tvmState.iY !== null ? `${tvmState.iY}%` : '-'}</div>
          </div>
          <div>
            <div className="text-[9px] text-slate-500 font-sans">PV</div>
            <div className="font-semibold text-slate-200 truncate">{tvmState.pv !== null ? tvmState.pv : '-'}</div>
          </div>
          <div>
            <div className="text-[9px] text-slate-500 font-sans">PMT</div>
            <div className="font-semibold text-slate-200 truncate">{tvmState.pmt !== null ? tvmState.pmt : '-'}</div>
          </div>
          <div>
            <div className="text-[9px] text-slate-500 font-sans">FV</div>
            <div className="font-semibold text-slate-200 truncate">{tvmState.fv !== null ? tvmState.fv : '-'}</div>
          </div>
        </div>
      )}

      {/* Content depending on Active Tab */}
      {activeTab === 'CASHFLOW' ? (
        <div className="p-3 space-y-2.5 max-h-80 overflow-y-auto">
          <div className="text-xs font-semibold text-slate-300 flex justify-between items-center">
            <span>Cash Flow Stream</span>
            <button
              onClick={() => {
                setCashFlows([
                  { id: 'cf0', cf: -1000, freq: 1 },
                  { id: 'cf1', cf: 300, freq: 1 },
                  { id: 'cf2', cf: 400, freq: 1 }
                ]);
                setCfResultNpv(null);
                setCfResultIrr(null);
              }}
              className="text-[10px] text-blue-400 hover:underline"
            >
              Reset CF
            </button>
          </div>

          <div className="space-y-1.5 text-xs">
            {cashFlows.map((item, idx) => (
              <div key={item.id} className="flex items-center space-x-2 bg-slate-800 p-1.5 rounded">
                <span className="font-mono text-slate-400 w-10">CF{idx}:</span>
                <input
                  type="number"
                  value={item.cf}
                  onChange={e => {
                    const val = parseFloat(e.target.value) || 0;
                    setCashFlows(cfs => cfs.map((c, i) => (i === idx ? { ...c, cf: val } : c)));
                  }}
                  className="bg-slate-900 border border-slate-700 rounded px-2 py-0.5 w-24 text-right font-mono text-white focus:outline-hidden focus:border-blue-500"
                />
                <span className="text-slate-400 text-[10px]">Freq:</span>
                <input
                  type="number"
                  min="1"
                  value={item.freq}
                  onChange={e => {
                    const val = parseInt(e.target.value) || 1;
                    setCashFlows(cfs => cfs.map((c, i) => (i === idx ? { ...c, freq: val } : c)));
                  }}
                  className="bg-slate-900 border border-slate-700 rounded px-1.5 py-0.5 w-12 text-center font-mono text-white focus:outline-hidden focus:border-blue-500"
                />
              </div>
            ))}
          </div>

          <div className="flex space-x-2 pt-1">
            <button
              onClick={() => {
                setCashFlows(cfs => [...cfs, { id: `cf${cfs.length}`, cf: 0, freq: 1 }]);
              }}
              className="px-2 py-1 bg-slate-700 hover:bg-slate-600 rounded text-xs text-slate-200 font-medium"
            >
              + Add Cash Flow
            </button>
          </div>

          <div className="border-t border-slate-800 pt-2 space-y-2 text-xs">
            <div className="flex items-center justify-between">
              <span className="text-slate-300">Discount Rate (I/Y %):</span>
              <input
                type="number"
                value={cfDiscountRate}
                onChange={e => setCfDiscountRate(parseFloat(e.target.value) || 0)}
                className="bg-slate-800 border border-slate-700 rounded px-2 py-0.5 w-20 text-right font-mono text-white"
              />
            </div>

            <div className="grid grid-cols-2 gap-2">
              <button
                onClick={() => {
                  try {
                    const npv = TVMEngine.computeNPV(cfDiscountRate, cashFlows);
                    setCfResultNpv(Math.round(npv * 100) / 100);
                  } catch {
                    setCfResultNpv(null);
                  }
                }}
                className="py-1.5 bg-blue-600 hover:bg-blue-500 rounded text-white font-bold text-center"
              >
                Compute NPV
              </button>
              <button
                onClick={() => {
                  try {
                    const irr = TVMEngine.computeIRR(cashFlows);
                    setCfResultIrr(Math.round(irr * 100) / 100);
                  } catch {
                    setCfResultIrr(null);
                  }
                }}
                className="py-1.5 bg-indigo-600 hover:bg-indigo-500 rounded text-white font-bold text-center"
              >
                Compute IRR
              </button>
            </div>

            {(cfResultNpv !== null || cfResultIrr !== null) && (
              <div className="bg-slate-950 p-2 rounded border border-slate-800 space-y-1 font-mono">
                {cfResultNpv !== null && (
                  <div className="flex justify-between text-emerald-400">
                    <span>NPV:</span>
                    <span className="font-bold">${cfResultNpv.toLocaleString()}</span>
                  </div>
                )}
                {cfResultIrr !== null && (
                  <div className="flex justify-between text-blue-400">
                    <span>IRR:</span>
                    <span className="font-bold">{cfResultIrr}%</span>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      ) : (
        /* Standard Keypad Grid */
        <div className="p-2.5 space-y-1.5">
          {/* TVM Row */}
          {activeTab === 'TVM' && (
            <div className="grid grid-cols-5 gap-1.5 mb-1.5">
              <button
                onClick={() => setCptActive(!cptActive)}
                className={`py-1.5 rounded text-xs font-bold transition-colors ${
                  cptActive ? 'bg-amber-500 text-black shadow-md' : 'bg-slate-700 text-amber-300 hover:bg-slate-600'
                }`}
              >
                CPT
              </button>
              <button
                onClick={() => handleTVMRegister('n')}
                className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-xs font-bold text-slate-100"
              >
                N
              </button>
              <button
                onClick={() => handleTVMRegister('iY')}
                className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-xs font-bold text-slate-100"
              >
                I/Y
              </button>
              <button
                onClick={() => handleTVMRegister('pv')}
                className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-xs font-bold text-slate-100"
              >
                PV
              </button>
              <button
                onClick={() => handleTVMRegister('pmt')}
                className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-xs font-bold text-slate-100"
              >
                PMT
              </button>
            </div>
          )}

          {/* Secondary Functions Row */}
          <div className="grid grid-cols-5 gap-1.5 text-xs">
            {activeTab === 'TVM' ? (
              <button
                onClick={() => handleTVMRegister('fv')}
                className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-xs font-bold text-slate-100"
              >
                FV
              </button>
            ) : (
              <button
                onClick={() => executeMathFunc('ln')}
                className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-slate-300 font-mono"
              >
                ln
              </button>
            )}
            <button
              onClick={() => executeMathFunc('sqrt')}
              className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-slate-300 font-mono"
            >
              √x
            </button>
            <button
              onClick={() => executeMathFunc('sq')}
              className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-slate-300 font-mono"
            >
              x²
            </button>
            <button
              onClick={() => executeMathFunc('inv')}
              className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-slate-300 font-mono"
            >
              1/x
            </button>
            <button
              onClick={() => performOperation('y^x')}
              className="py-1.5 bg-slate-800 hover:bg-slate-700 rounded text-slate-300 font-mono"
            >
              yˣ
            </button>
          </div>

          {/* Row 1: Clear, Memory, Ops */}
          <div className="grid grid-cols-4 gap-1.5 text-xs font-semibold">
            <button
              onClick={clearAll}
              className="py-2 bg-red-900/60 hover:bg-red-800 rounded text-red-200 font-bold"
            >
              CLR ALL
            </button>
            <button
              onClick={clearEntry}
              className="py-2 bg-slate-700 hover:bg-slate-600 rounded text-slate-200"
            >
              CE
            </button>
            <button
              onClick={backspace}
              className="py-2 bg-slate-700 hover:bg-slate-600 rounded text-slate-200"
            >
              ⌫
            </button>
            <button
              onClick={() => performOperation('÷')}
              className="py-2 bg-amber-600 hover:bg-amber-500 rounded text-white text-sm"
            >
              ÷
            </button>
          </div>

          {/* Row 2: 7, 8, 9, x */}
          <div className="grid grid-cols-4 gap-1.5 text-sm font-semibold">
            <button
              onClick={() => inputDigit('7')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              7
            </button>
            <button
              onClick={() => inputDigit('8')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              8
            </button>
            <button
              onClick={() => inputDigit('9')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              9
            </button>
            <button
              onClick={() => performOperation('×')}
              className="py-2.5 bg-amber-600 hover:bg-amber-500 rounded text-white"
            >
              ×
            </button>
          </div>

          {/* Row 3: 4, 5, 6, - */}
          <div className="grid grid-cols-4 gap-1.5 text-sm font-semibold">
            <button
              onClick={() => inputDigit('4')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              4
            </button>
            <button
              onClick={() => inputDigit('5')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              5
            </button>
            <button
              onClick={() => inputDigit('6')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              6
            </button>
            <button
              onClick={() => performOperation('-')}
              className="py-2.5 bg-amber-600 hover:bg-amber-500 rounded text-white"
            >
              −
            </button>
          </div>

          {/* Row 4: 1, 2, 3, + */}
          <div className="grid grid-cols-4 gap-1.5 text-sm font-semibold">
            <button
              onClick={() => inputDigit('1')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              1
            </button>
            <button
              onClick={() => inputDigit('2')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              2
            </button>
            <button
              onClick={() => inputDigit('3')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              3
            </button>
            <button
              onClick={() => performOperation('+')}
              className="py-2.5 bg-amber-600 hover:bg-amber-500 rounded text-white"
            >
              +
            </button>
          </div>

          {/* Row 5: 0, ., +/-, = */}
          <div className="grid grid-cols-4 gap-1.5 text-sm font-semibold">
            <button
              onClick={() => inputDigit('0')}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white shadow-xs"
            >
              0
            </button>
            <button
              onClick={inputDecimal}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white"
            >
              .
            </button>
            <button
              onClick={toggleSign}
              className="py-2.5 bg-slate-800 hover:bg-slate-700 rounded text-white"
            >
              +/−
            </button>
            <button
              onClick={handleEquals}
              className="py-2.5 bg-blue-600 hover:bg-blue-500 rounded text-white shadow-md font-bold"
            >
              =
            </button>
          </div>

          {/* Bottom Utility Controls */}
          {activeTab === 'TVM' && (
            <div className="flex justify-between items-center pt-1 px-1 text-[11px] text-slate-400">
              <button
                onClick={toggleTVMMode}
                className="px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-slate-300"
              >
                Mode: <span className="font-bold text-amber-400">{tvmState.mode}</span>
              </button>
              <button
                onClick={clearTVM}
                className="px-2 py-0.5 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 flex items-center space-x-1"
              >
                <RotateCcw className="w-3 h-3" />
                <span>CLR TVM</span>
              </button>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
