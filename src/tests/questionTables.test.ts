import { describe, it, expect } from 'vitest';
import { QuestionService } from '../services/questionService';
import { mock1Questions } from '../data/mock1Questions';
import { mock2Questions } from '../data/mock2Questions';
import { mock3Questions } from '../data/mock3Questions';
import { mock4Questions } from '../data/mock4Questions';
import { mock5Questions } from '../data/mock5Questions';

describe('CFA Question Table Reconstruction & Verification Tests', () => {
  const allQuestions = QuestionService.getAllQuestions();

  it('verifies all 5 questions from the user screenshot issues have clean, valid tables', () => {
    // 1. MOCK1-S1-Q084 (Company 1, 2, 3 across Years 1-3 Revenue and Debt/Capital)
    const q84 = allQuestions.find(q => q.id === 'MOCK1-S1-Q084');
    expect(q84).toBeDefined();
    expect(q84!.questionType).toBe('table');
    expect(q84!.tableData).toBeDefined();
    expect(q84!.tableData!.headers).toEqual(['Company', 'Year 1 Revenue ($M)', 'Year 2 Revenue ($M)', 'Year 3 Revenue ($M)', 'Year 3 Debt/Capital']);
    expect(q84!.tableData!.rows.length).toBe(3);
    expect(q84!.tableData!.rows[0]).toEqual(['Company 1', '10', '11', '9', '0%']);
    expect(q84!.tableData!.rows[1]).toEqual(['Company 2', '30', '36', '44', '8%']);
    expect(q84!.tableData!.rows[2]).toEqual(['Company 3', '100', '95', '97', '25%']);
    expect(q84!.questionText).toContain('[TABLE]');
    expect(q84!.questionText).toContain('The company in the growth phase of its lifecycle is most likely:');

    // 2. MOCK1-S1-Q047 (Net income, common/preferred dividends, shares)
    const q47 = allQuestions.find(q => q.id === 'MOCK1-S1-Q047');
    expect(q47).toBeDefined();
    expect(q47!.questionType).toBe('table');
    expect(q47!.tableData).toBeDefined();
    expect(q47!.tableData!.headers).toEqual(['Financial Metric', 'Amount']);
    expect(q47!.tableData!.rows.length).toBe(4);
    expect(q47!.tableData!.rows[0]).toEqual(['Net income', '$3,100,000']);
    expect(q47!.tableData!.rows[1]).toEqual(['Cash dividends paid on common stock', '$775,000']);
    expect(q47!.questionText).toContain('[TABLE]');
    expect(q47!.questionText).toContain('basic earnings per share for the fiscal year is closest to:');

    // 3. MOCK1-S1-Q078 (Net profit margin, depreciation, WC decrease, FC increase, market share)
    const q78 = allQuestions.find(q => q.id === 'MOCK1-S1-Q078');
    expect(q78).toBeDefined();
    expect(q78!.questionType).toBe('table');
    expect(q78!.tableData).toBeDefined();
    expect(q78!.tableData!.headers).toEqual(['Financial Metric', 'Forecasted Value']);
    expect(q78!.tableData!.rows.length).toBe(5);
    expect(q78!.tableData!.rows[0]).toEqual(['Net profit margin', '18%']);
    expect(q78!.tableData!.rows[4]).toEqual(['Market share', '9%']);
    expect(q78!.questionText).toContain('[TABLE]');
    expect(q78!.questionText).toContain('free cash flow to the firm is closest to:');

    // 4. MOCK1-S1-Q082 (Account cash flows and returns)
    const q82 = allQuestions.find(q => q.id === 'MOCK1-S1-Q082');
    expect(q82).toBeDefined();
    expect(q82!.questionType).toBe('table');
    expect(q82!.tableData).toBeDefined();
    expect(q82!.tableData!.headers).toEqual(['Year', 'Beginning-of-Year Inflow', 'Beginning-of-Year Outflow', 'Return for Year']);
    expect(q82!.tableData!.rows.length).toBe(2);
    expect(q82!.tableData!.rows[0]).toEqual(['1', '€10,000', '€0', '-22%']);
    expect(q82!.tableData!.rows[1]).toEqual(['2', '€0', '€1,000', '24%']);
    expect(q82!.questionText).toContain('[TABLE]');

    // 5. MOCK1-S1-Q051 (Contract price, expected costs, incurred costs, bonus)
    const q51 = allQuestions.find(q => q.id === 'MOCK1-S1-Q051');
    expect(q51).toBeDefined();
    expect(q51!.questionType).toBe('table');
    expect(q51!.tableData).toBeDefined();
    expect(q51!.tableData!.headers).toEqual(['Contract Item', 'Amount ($ millions)']);
    expect(q51!.tableData!.rows.length).toBe(4);
    expect(q51!.tableData!.rows[0]).toEqual(['Contract price', '108']);
    expect(q51!.tableData!.rows[3]).toEqual(['Bonus for on-time completion', '6']);
    expect(q51!.questionText).toContain('[TABLE]');
  });

  it('verifies that EVERY table in the entire question bank has matching column counts and clean rows', () => {
    const tableQuestions = allQuestions.filter(q => q.tableData);
    expect(tableQuestions.length).toBeGreaterThanOrEqual(150);

    for (const q of tableQuestions) {
      const { headers, rows } = q.tableData!;
      expect(headers.length, `Question ${q.id} headers length`).toBeGreaterThanOrEqual(2);
      expect(rows.length, `Question ${q.id} rows length`).toBeGreaterThanOrEqual(1);

      for (let rIdx = 0; rIdx < rows.length; rIdx++) {
        const row = rows[rIdx];
        expect(row.length, `Question ${q.id} row ${rIdx} length`).toBe(headers.length);
        for (let cIdx = 0; cIdx < row.length; cIdx++) {
          expect(row[cIdx], `Question ${q.id} cell [${rIdx}, ${cIdx}]`).toBeDefined();
          expect(String(row[cIdx]).trim(), `Question ${q.id} cell [${rIdx}, ${cIdx}] should not be empty`).not.toBe('');
        }
      }

      // Check that questionText has [TABLE] placeholder
      expect(q.questionText, `Question ${q.id} questionText`).toContain('[TABLE]');
      expect(q.questionType).toBe('table');
    }
  });

  it('verifies table question counts across all 5 full mocks', () => {
    const m1Tables = mock1Questions.filter(q => q.tableData);
    const m2Tables = mock2Questions.filter(q => q.tableData);
    const m3Tables = mock3Questions.filter(q => q.tableData);
    const m4Tables = mock4Questions.filter(q => q.tableData);
    const m5Tables = mock5Questions.filter(q => q.tableData);

    expect(m1Tables.length).toBe(29);
    expect(m2Tables.length).toBe(34);
    expect(m3Tables.length).toBe(26);
    expect(m4Tables.length).toBe(30);
    expect(m5Tables.length).toBe(22);
  });

  it('verifies ZERO questions in the entire question bank contain /var/folders/ or raw OCR page header leaks', () => {
    for (const q of allQuestions) {
      expect(q.questionText, `Question ${q.id} stem contains /var/folders/`).not.toContain('/var/folders/');
      expect(q.explanation, `Question ${q.id} explanation contains /var/folders/`).not.toContain('/var/folders/');
      expect(q.explanation, `Question ${q.id} explanation contains Level I CFA Program header`).not.toContain('Level I CFA Program');
      expect(q.explanation, `Question ${q.id} explanation contains Question XX of 90 leak`).not.toMatch(/Question\s+\d+\s+of\s+90/);
    }
  });

  it('verifies Mock 1 solutions with tabular calculations contain properly caged Markdown tables', () => {
    // Q064: 5-column target semideviation calculation table in solution
    const q64 = allQuestions.find(q => q.id === 'MOCK1-S1-Q064');
    expect(q64).toBeDefined();
    expect(q64!.explanation).toContain('| Year | Observation | Deviation from the 4% Target | Deviations below the Target | Squared Deviations below the Target |');
    expect(q64!.explanation).toContain('| 1 | 5% | 1% | — | — |');
    expect(q64!.explanation).toContain('| 2 | -2% | -6% | -6% | 0.0036 |');
    expect(q64!.explanation).toContain('| **Sum** | | | | **0.0037** |');
    expect(q64!.explanation).toContain('target semideviation =');

    // Q088: Trader order book execution schedule in solution
    const q88 = allQuestions.find(q => q.id === 'MOCK1-S2-Q088');
    expect(q88).toBeDefined();
    expect(q88!.explanation).toContain('| Order Execution Tier | Traded Shares | Limit Price (CHF) | Total Value (CHF) |');
    expect(q88!.explanation).toContain('| Tier 1 (Best Bid) | 2,000 | 42.56 | 85,120 |');
    expect(q88!.explanation).toContain('| **Total Executed** | **6,000** | — | **255,200** |');

    // Q050: Index return comparison schedule
    const q50 = allQuestions.find(q => q.id === 'MOCK1-S2-Q050');
    expect(q50).toBeDefined();
    expect(q50!.explanation).toContain('| Index Weighting Method | Calculation Method | Resulting Return |');
    expect(q50!.explanation).toContain('| **Price-Weighted** |');
    expect(q50!.explanation).toContain('| **Equal-Weighted** |');

    // Q069: Hedge fund fee schedule
    const q69 = allQuestions.find(q => q.id === 'MOCK1-S2-Q069');
    expect(q69).toBeDefined();
    expect(q69!.explanation).toContain('| Year | Beginning AUM | Ending AUM | Management Fee (2%) | High-Water Mark | Gain Above HWM | Performance Fee (20%) | Total Fees Earned |');
  });

  it('verifies StorageService.hydrateStoredQuestions restores tableData and explanations to legacy cached questions', async () => {
    const { StorageService } = await import('../services/storageService');
    // Simulate legacy cached question from localStorage with missing tableData and old explanation
    const staleQuestion = {
      id: 'MOCK1-S1-Q064',
      session: 1 as const,
      topic: 'Quantitative Methods' as const,
      subtopic: 'Statistical Measures of Asset Returns',
      difficulty: 'Medium' as const,
      questionText: 'An analyst gathers the following annual returns on a stock: Year 1 5% Year 2 -2%...',
      questionType: 'standard' as const,
      choices: { A: '3.0%', B: '3.5%', C: '4.2%' },
      correctAnswer: 'B' as const,
      explanation: 'Old stale explanation without tables and with /var/folders/ leak',
      tags: ['dispersion']
      // Notice tableData is missing!
    };

    const hydrated = StorageService.hydrateStoredQuestions([staleQuestion as any]);
    expect(hydrated.length).toBe(1);
    expect(hydrated[0].tableData).toBeDefined();
    expect(hydrated[0].tableData!.headers).toEqual(['Year', 'Return']);
    expect(hydrated[0].questionText).toContain('[TABLE]');
    expect(hydrated[0].explanation).toContain('| Year | Observation | Deviation from the 4% Target |');
    expect(hydrated[0].explanation).not.toContain('/var/folders/');
  });
});

