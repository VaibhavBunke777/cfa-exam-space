import React, { useState } from 'react';
import {
  X,
  BookOpen,
  FileText,
  ExternalLink,
  Calculator,
  Target,
  BarChart2,
  Sparkles
} from 'lucide-react';
import { CFATopic, OFFICIAL_2026_TOPIC_WEIGHTS } from '../../types';

interface SecretSauceModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSelectTopicPractice?: (topic: CFATopic) => void;
}

export interface TopicRevisionDetail {
  topic: CFATopic;
  session: 1 | 2;
  secretSauceLabel: string;
  secretSaucePage: number;
  secretSauceRange: string;
  formulaSheetPage: number;
  masterSheetPage: number;
  questionCount: number;
  keyTopics: string[];
  mustKnowRules: string[];
  visualHighlights: string;
}

export const TOPIC_REVISION_DATA: TopicRevisionDetail[] = [
  {
    topic: 'Ethical and Professional Standards',
    session: 1,
    secretSauceLabel: 'Ethics & Code of Conduct',
    secretSaucePage: 200,
    secretSauceRange: 'pp. 200–208',
    formulaSheetPage: 3,
    masterSheetPage: 4,
    questionCount: 336,
    keyTopics: ['Code of Ethics (6 tenets)', 'Standards I–VII Guidance', 'Mosaic Theory vs MNPI', 'GIPS Compliance & Composites'],
    mustKnowRules: [
      'Stricter law or Standard applies [I(A)]',
      'Lavish client gifts need employer disclosure [I(B)]',
      'Mosaic Theory: Public + nonmaterial nonpublic is permitted [II(A)]',
      'Recommended record retention: 7 years [V(C)]',
      'Priority: Clients > Employer > Personal Accounts [VI(B)]'
    ],
    visualHighlights: 'Decision Framework Diagram, Mosaic Theory Decision Tree, Standards I–VII Action Table'
  },
  {
    topic: 'Quantitative Methods',
    session: 1,
    secretSauceLabel: 'Quant Methods, TVM & Probability',
    secretSaucePage: 5,
    secretSauceRange: 'pp. 5–22',
    formulaSheetPage: 5,
    masterSheetPage: 8,
    questionCount: 287,
    keyTopics: ['Time Value of Money (TVM/EAR)', 'Money Market Yields (BDY, MMY, EAY)', 'Bayes Formula & Chebyshev', 'Hypothesis Testing & Regression'],
    mustKnowRules: [
      'EAR = (1 + r/m)^m - 1; Continuous: EAR = e^r - 1',
      'Yield hierarchy: EAY > MMY > BDY for discount instruments',
      'Geometric Mean for multi-period growth; Arithmetic for single-period forecast',
      'Type I error (α) = reject true H0; Type II (β) = fail to reject false H0',
      'Reject H0 if p-value < α or |t_stat| > |t_crit|'
    ],
    visualHighlights: 'Normal Curve & Confidence Intervals, Hypothesis Testing Rejection Regions, Regression Scatter & Residuals'
  },
  {
    topic: 'Economics',
    session: 1,
    secretSauceLabel: 'Microeconomics, Macro & FX Markets',
    secretSaucePage: 23,
    secretSauceRange: 'pp. 23–38',
    formulaSheetPage: 7,
    masterSheetPage: 10,
    questionCount: 194,
    keyTopics: ['Elasticity of Demand & Supply', 'Market Structures (4 models)', 'Fiscal & Monetary Multipliers', 'FX Cross-Rates & CIRP'],
    mustKnowRules: [
      'TR maximized where |price elasticity| = 1',
      'Short-run shutdown: P < AVC; Long-run exit: P < ATC',
      'Neutral Rate = Trend Real GDP Growth + Target Inflation',
      'Fiscal multiplier = 1 / [1 - MPC(1 - t)]',
      'Covered Interest Rate Parity: F/S = (1 + r_price) / (1 + r_base)'
    ],
    visualHighlights: 'Firm Cost Curves (MC/ATC/AVC Breakeven & Shutdown), Elasticity vs TR Graph, 4 Market Structures Matrix, AD-AS Stagflation'
  },
  {
    topic: 'Financial Statement Analysis',
    session: 1,
    secretSauceLabel: 'FSA, Inventory, Leases, Taxes & DuPont',
    secretSaucePage: 53,
    secretSauceRange: 'pp. 53–87',
    formulaSheetPage: 8,
    masterSheetPage: 12,
    questionCount: 442,
    keyTopics: ['Diluted EPS & Treasury Stock Method', 'Direct vs Indirect CFO', 'FIFO vs LIFO Reserve Adjustments', 'Leases (IFRS 16 / ASC 842)', '3-Stage & 5-Stage DuPont'],
    mustKnowRules: [
      'Anti-dilution: Exclude convertibles/options if diluted EPS > basic EPS',
      'LIFO to FIFO: Inv_FIFO = Inv_LIFO + LIFO Reserve; COGS_FIFO = COGS_LIFO - ΔReserve',
      'IFRS allows inventory write-down reversals; US GAAP strictly prohibits',
      'IFRS leases: all finance leases (front-loaded expense: interest + depr)',
      '5-Stage DuPont: Tax Burden × Interest Burden × EBIT Margin × Asset Turnover × Leverage'
    ],
    visualHighlights: 'IFRS vs US GAAP 10-Area Master Matrix, Diluted EPS Step-by-Step Algorithm, LIFO Reserve Adjustments Table'
  },
  {
    topic: 'Corporate Finance',
    session: 2,
    secretSauceLabel: 'Corporate Issuers, Working Capital & WACC',
    secretSaucePage: 39,
    secretSauceRange: 'pp. 39–52',
    formulaSheetPage: 10,
    masterSheetPage: 14,
    questionCount: 112,
    keyTopics: ['Cash Conversion Cycle (CCC)', 'Cost of Trade Credit', 'NPV vs IRR Conflicts', 'WACC & Flotation Costs', 'Operating & Financial Leverage'],
    mustKnowRules: [
      'CCC = Days Inventory + Days Receivables - Days Payables',
      'For mutually exclusive projects with conflict, ALWAYS choose higher NPV',
      'Flotation costs: Deduct as upfront cash expense at t=0; DO NOT increase WACC',
      'DOL = %ΔEBIT / %ΔSales; DFL = %ΔEPS / %ΔEBIT; DTL = DOL × DFL',
      'MM Proposition I with taxes: V_L = V_U + t × D'
    ],
    visualHighlights: 'CCC Timeline Diagram (DIO, DSO, DPO), NPV Profile Graph with Crossover Rate, MM Leverage Curves'
  },
  {
    topic: 'Equities',
    session: 2,
    secretSauceLabel: 'Equity Valuation, Markets & Industry',
    secretSaucePage: 88,
    secretSauceRange: 'pp. 88–115',
    formulaSheetPage: 11,
    masterSheetPage: 16,
    questionCount: 420,
    keyTopics: ['Margin Call Formulas (Long & Short)', 'Index Weighting Methodologies', 'EMH Forms & Market Anomalies', 'Gordon Growth & Multi-Stage DDM', 'Justified P/E Multiples'],
    mustKnowRules: [
      'Margin Call Price (Long) = P0 × (1 - Initial Margin) / (1 - Maintenance Margin)',
      'Price-weighted requires divisor adjustment for splits; Value-weighted dominated by mega-caps',
      'Semi-strong EMH: Fundamental analysis cannot achieve abnormal returns',
      'Gordon Growth: P0 = D1 / (r - g) = D0(1 + g) / (r - g); watch D0 vs D1!',
      'Justified Forward P/E = (1 - b) / (r - g); Trailing P/E = (1 - b)(1 + g) / (r - g)'
    ],
    visualHighlights: 'Industry Life Cycle S-Curve (5 Stages), Porter Five Forces Diagram, Margin Call Formulas'
  },
  {
    topic: 'Fixed Income',
    session: 2,
    secretSauceLabel: 'Fixed Income Valuation, Duration & Risk',
    secretSaucePage: 116,
    secretSauceRange: 'pp. 116–147',
    formulaSheetPage: 12,
    masterSheetPage: 18,
    questionCount: 368,
    keyTopics: ['Bond Pricing & Accrued Interest', 'Yield Spreads (G, I, Z-spread, OAS)', 'Modified, Approximate & Effective Duration', 'Total Price Change with Convexity', 'MBS Contraction & Extension Risk'],
    mustKnowRules: [
      'Full (Dirty) Price = Clean Price + Accrued Interest [PMT × (t/T)]',
      'Callable Bond: OAS < Z-spread; Exhibits negative convexity at low yields',
      '%ΔPrice ≈ - AnnModDur × Δy + 0.5 × AnnConvexity × (Δy)^2',
      'Duration Gap = MacDur - Investment Horizon (Gap > 0: price risk dominates)',
      'MBS Contraction risk: Rates drop → prepayments speed up → bond life shortens'
    ],
    visualHighlights: 'Secret Sauce Figures 1 & 2 Maturity Spectrum, Bond Price-Yield Duration & Convexity'
  },
  {
    topic: 'Derivatives and Risk Management',
    session: 2,
    secretSauceLabel: 'Derivatives, Parity & Binomial Valuation',
    secretSaucePage: 148,
    secretSauceRange: 'pp. 148–161',
    formulaSheetPage: 14,
    masterSheetPage: 20,
    questionCount: 146,
    keyTopics: ['Forward Contract Pricing & Value', 'Futures vs Forwards', 'Put-Call Parity & Synthetic Assets', 'One-Period Binomial Option Pricing'],
    mustKnowRules: [
      'Forward Price: F0(T) = [S0 - PV(I) + PV(C)](1 + r)^T',
      'Forward Value at time t: Vt(T) = St - PV(I) + PV(C) - F0(T) / (1 + r)^(T - t)',
      'Put-Call Parity: C + X / (1 + r)^T = S + P (Fiduciary Call = Protective Put)',
      'Synthetic Stock: S = C + X / (1 + r)^T - P',
      'Risk-neutral probability: π = [(1 + r) - d] / (u - d); Option Delta h = (Cu - Cd) / (Su - Sd)'
    ],
    visualHighlights: 'Option Payoff/Profit Diagrams, Synthetic Put-Call Parity, 1-Period Binomial Tree Diagram'
  },
  {
    topic: 'Alternative Investments',
    session: 2,
    secretSauceLabel: 'Alts, Hedge Funds, PE, Real Estate & Crypto',
    secretSaucePage: 162,
    secretSauceRange: 'pp. 162–176',
    formulaSheetPage: 15,
    masterSheetPage: 22,
    questionCount: 153,
    keyTopics: ['Hedge Fund 2/20 Fee Structures', 'Hurdle Rates (Soft vs Hard) & HWM', 'Private Equity (LBO vs VC)', 'Cap Rate & Property Valuation', 'Commodities: Contango vs Backwardation'],
    mustKnowRules: [
      'Management fee on beginning vs ending AUM; Incentive fee gross vs net of mgmt fee',
      'Soft hurdle pays fee on entire return; Hard hurdle pays fee only on excess',
      'High-water mark: No incentive fee until past drawdowns are fully recovered',
      'Real Estate Value = Net Operating Income (NOI) / Capitalization Rate',
      'Contango (F > S): Negative roll yield; Backwardation (F < S): Positive roll yield'
    ],
    visualHighlights: 'American vs European Waterfalls, Contango vs Backwardation Term Structures'
  },
  {
    topic: 'Portfolio Construction',
    session: 2,
    secretSauceLabel: 'Portfolio Mgmt, CAL/CML/SML, Biases & IPS',
    secretSaucePage: 177,
    secretSauceRange: 'pp. 177–199',
    formulaSheetPage: 16,
    masterSheetPage: 24,
    questionCount: 352,
    keyTopics: ['Two-Asset Portfolio Variance', 'CAL vs CML vs SML (CAPM)', 'Performance Ratios (Sharpe, Treynor, Alpha)', 'Cognitive Errors vs Emotional Biases', 'IPS Components & RRTTLLU Constraints'],
    mustKnowRules: [
      'CAL slope = Sharpe Ratio; CML applies to efficient portfolios (total risk σ)',
      'SML applies to all assets (systematic risk Beta); CAPM: E(R) = Rf + β[E(Rm) - Rf]',
      'Asset above SML is undervalued (alpha > 0, attractive buy); below is overvalued',
      'Cognitive errors can be moderated; Emotional biases must be adapted to',
      'If willingness and ability to take risk conflict, ability takes precedence'
    ],
    visualHighlights: 'Secret Sauce Figure 11 (Institutions Matrix), SML vs CML, Cognitive vs Emotional Biases Matrix'
  }
];

export const SecretSauceModal: React.FC<SecretSauceModalProps> = ({
  isOpen,
  onClose,
  onSelectTopicPractice
}) => {
  const [filterSession, setFilterSession] = useState<'all' | 1 | 2>('all');

  if (!isOpen) return null;

  const filteredTopics = TOPIC_REVISION_DATA.filter(item => {
    if (filterSession === 'all') return true;
    return item.session === filterSession;
  });

  return (
    <div className="fixed inset-0 z-50 overflow-y-auto bg-slate-900/70 backdrop-blur-xs flex items-center justify-center p-3 sm:p-5 animate-in fade-in duration-200">
      <div className="relative w-full max-w-5xl rounded-2xl bg-white shadow-2xl border border-slate-200 overflow-hidden flex flex-col max-h-[94vh]">
        {/* Modal Top Header */}
        <div className="bg-linear-to-r from-blue-950 via-indigo-900 to-slate-900 text-white p-5 sm:p-6 shrink-0 relative">
          <button
            onClick={onClose}
            className="absolute top-4 right-4 p-2 rounded-xl text-slate-300 hover:text-white hover:bg-white/10 transition-colors cursor-pointer"
            title="Close modal"
          >
            <X className="w-5 h-5" />
          </button>

          <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-4 pr-10">
            <div>
              <div className="flex items-center space-x-2 mb-1.5 flex-wrap gap-y-1">
                <span className="bg-amber-400/20 text-amber-300 border border-amber-400/40 text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full flex items-center gap-1">
                  <Sparkles className="w-2.5 h-2.5" />
                  Official 2025/2026 Curriculum Companion
                </span>
                <span className="bg-blue-400/20 text-blue-200 border border-blue-400/40 text-[10px] font-mono font-bold px-2 py-0.5 rounded-full">
                  2,810 Exam Questions Analyzed
                </span>
              </div>
              <h2 className="text-xl sm:text-2xl font-black text-white tracking-tight flex items-center gap-2">
                <BookOpen className="w-6 h-6 text-amber-400" />
                CFA Level I Master Revision Compendium
              </h2>
              <p className="text-xs sm:text-sm text-slate-300 mt-1 max-w-2xl">
                Exhaustive visual graphs, master comparative matrices, step-by-step calculation algorithms, and exact page cross-references to Schweser Secret Sauce.
              </p>
            </div>

            {/* Quick Full PDF Downloads */}
            <div className="flex flex-wrap gap-2 shrink-0">
              <a
                href="/CFA_Level_1_Comprehensive_Theoretical_Treatise.pdf"
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center justify-center space-x-1.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white font-bold px-3.5 py-2 text-xs shadow-md transition-all"
                title="Open 50-Page Exhaustive Theoretical Treatise covering all 10 CFA Level I topic areas from first principles"
              >
                <BookOpen className="w-3.5 h-3.5 text-white" />
                <span>Theory Treatise (50p)</span>
                <ExternalLink className="w-3 h-3" />
              </a>

              <a
                href="/CFA_Level_1_Secret_Sauce_Visual_Master_Notes.pdf"
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center justify-center space-x-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-bold px-3.5 py-2 text-xs shadow-md transition-all"
                title="Open 15-Page High-Density Visual Master Notes with Flowcharts, Graphs & Spectrum Tables"
              >
                <FileText className="w-3.5 h-3.5 text-white" />
                <span>Visual Notes (15p)</span>
                <ExternalLink className="w-3 h-3" />
              </a>

              <a
                href="/CFA_Level_1_Super_Master_Revision_Compendium.pdf"
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center justify-center space-x-1.5 rounded-xl bg-indigo-500 hover:bg-indigo-400 text-white font-bold px-3.5 py-2 text-xs shadow-md transition-all"
                title="Open 27-Page Super Master Compendium with 2,810 QB Analysis, Secret Sauce Figures 1, 2, 11 & Sequenced Tiers"
              >
                <BarChart2 className="w-3.5 h-3.5" />
                <span>Master Compendium (27p)</span>
                <ExternalLink className="w-3 h-3" />
              </a>

              <a
                href="/Secret_Sauce_2025.pdf"
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center justify-center space-x-1.5 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-bold px-3 py-2 text-xs shadow-md transition-all"
                title="Open the complete 252-page Schweser Secret Sauce 2025 book"
              >
                <BookOpen className="w-3.5 h-3.5" />
                <span>Secret Sauce Book (252p)</span>
                <ExternalLink className="w-3 h-3" />
              </a>
            </div>
          </div>

          {/* Session Switcher Pills */}
          <div className="mt-4 pt-4 border-t border-white/10 flex items-center justify-between flex-wrap gap-2 text-xs">
            <div className="flex items-center space-x-2">
              <span className="text-slate-300 font-medium">Filter Session:</span>
              <button
                onClick={() => setFilterSession('all')}
                className={`px-3 py-1 rounded-lg font-bold transition-colors cursor-pointer ${
                  filterSession === 'all'
                    ? 'bg-white text-blue-950'
                    : 'bg-white/10 text-slate-200 hover:bg-white/20'
                }`}
              >
                All 10 Topics
              </button>
              <button
                onClick={() => setFilterSession(1)}
                className={`px-3 py-1 rounded-lg font-bold transition-colors cursor-pointer ${
                  filterSession === 1
                    ? 'bg-blue-500 text-white'
                    : 'bg-white/10 text-slate-200 hover:bg-white/20'
                }`}
              >
                Session 1 (Ethics, Quant, Eco, FSA)
              </button>
              <button
                onClick={() => setFilterSession(2)}
                className={`px-3 py-1 rounded-lg font-bold transition-colors cursor-pointer ${
                  filterSession === 2
                    ? 'bg-blue-500 text-white'
                    : 'bg-white/10 text-slate-200 hover:bg-white/20'
                }`}
              >
                Session 2 (Corp, Equities, FI, Derivs, Alts, PM)
              </button>
            </div>

            <span className="text-slate-300 text-[11px] font-mono">
              Click any guide link below to open directly in a new tab
            </span>
          </div>
        </div>

        {/* Modal Scrollable Body */}
        <div className="p-4 sm:p-6 overflow-y-auto space-y-4 bg-slate-50 flex-1">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {filteredTopics.map((item) => {
              const weightObj = OFFICIAL_2026_TOPIC_WEIGHTS[item.topic];
              const weightStr = weightObj
                ? `${Math.round(weightObj.min * 100)}–${Math.round(weightObj.max * 100)}%`
                : 'N/A';

              return (
                <div
                  key={item.topic}
                  className="rounded-xl border border-slate-200 hover:border-slate-300 p-4 transition-all bg-white shadow-xs flex flex-col justify-between"
                >
                  <div>
                    {/* Topic Header Row */}
                    <div className="flex items-start justify-between gap-2 mb-2">
                      <div>
                        <div className="flex items-center gap-1.5 mb-1">
                          <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-blue-50 text-blue-700 border border-blue-200">
                            Session {item.session}
                          </span>
                          <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-slate-100 text-slate-700">
                            Weight: {weightStr}
                          </span>
                        </div>
                        <h3 className="font-bold text-slate-900 text-sm leading-snug">
                          {item.topic}
                        </h3>
                      </div>

                      <span className="text-[11px] font-mono font-bold text-emerald-700 bg-emerald-50 px-2 py-1 rounded border border-emerald-200 shrink-0">
                        {item.questionCount} Qs
                      </span>
                    </div>

                    {/* High Yield Visual / Graph Highlight Banner */}
                    <div className="mb-2.5 rounded-md bg-indigo-50/70 border border-indigo-200/80 px-2 py-1.5 text-[11px] text-indigo-900 font-medium flex items-start gap-1.5">
                      <BarChart2 className="w-3.5 h-3.5 text-indigo-600 shrink-0 mt-0.5" />
                      <span><strong>Key Graphs & Tables:</strong> {item.visualHighlights}</span>
                    </div>

                    {/* High Yield Subtopic Badges */}
                    <div className="flex flex-wrap gap-1 mb-2.5">
                      {item.keyTopics.map((k, idx) => (
                        <span
                          key={idx}
                          className="text-[10px] font-medium bg-slate-100 text-slate-600 px-1.5 py-0.5 rounded"
                        >
                          {k}
                        </span>
                      ))}
                    </div>

                    {/* Must-Know Tested Rules */}
                    <div className="bg-slate-50 rounded-lg p-2.5 border border-slate-200/80 mb-3 space-y-1">
                      <span className="text-[10px] font-bold text-slate-500 uppercase tracking-wider block">
                        Core Exam Tested Rules:
                      </span>
                      <ul className="text-[11px] text-slate-700 space-y-0.5 list-disc list-inside">
                        {item.mustKnowRules.slice(0, 3).map((rule, rIdx) => (
                          <li key={rIdx} className="leading-tight">
                            {rule}
                          </li>
                        ))}
                      </ul>
                    </div>
                  </div>

                  {/* Direct Jump Links Bar */}
                  <div className="pt-2.5 border-t border-slate-100 flex flex-wrap items-center justify-between gap-1.5">
                    <div className="flex flex-wrap items-center gap-1.5">
                      <a
                        href={`/CFA_Level_1_Super_Master_Revision_Compendium.pdf#page=${item.masterSheetPage}`}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center space-x-1 text-indigo-700 hover:text-indigo-900 bg-indigo-50 hover:bg-indigo-100 px-2 py-1 rounded-md border border-indigo-200 font-bold text-[11px] transition-colors"
                        title="Open the Super Master Compendium for this topic"
                      >
                        <BarChart2 className="w-3 h-3 text-indigo-600" />
                        <span>Compendium (p. {item.masterSheetPage})</span>
                        <ExternalLink className="w-2.5 h-2.5 text-indigo-400" />
                      </a>

                      <a
                        href={`/Secret_Sauce_2025.pdf#page=${item.secretSaucePage}`}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center space-x-1 text-blue-700 hover:text-blue-900 bg-blue-50 hover:bg-blue-100 px-2 py-1 rounded-md border border-blue-200 font-semibold text-[11px] transition-colors"
                        title="Jump directly to this reading in Schweser Secret Sauce"
                      >
                        <BookOpen className="w-3 h-3 text-blue-600" />
                        <span>Secret Sauce {item.secretSauceRange}</span>
                        <ExternalLink className="w-2.5 h-2.5 text-blue-400" />
                      </a>

                      <a
                        href={`/CFA_Level_1_Secret_Sauce_Formula_Sheet.pdf#page=${item.formulaSheetPage}`}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center space-x-1 text-slate-700 hover:text-slate-900 bg-slate-100 hover:bg-slate-200 px-2 py-1 rounded-md border border-slate-200 font-semibold text-[11px] transition-colors"
                        title="Open the quick formula sheet for this topic"
                      >
                        <FileText className="w-3 h-3 text-slate-600" />
                        <span>Formulas (p. {item.formulaSheetPage})</span>
                        <ExternalLink className="w-2.5 h-2.5 text-slate-400" />
                      </a>
                    </div>

                    {onSelectTopicPractice && (
                      <button
                        onClick={() => onSelectTopicPractice(item.topic)}
                        className="inline-flex items-center space-x-1 text-blue-700 hover:text-blue-900 bg-blue-50/80 hover:bg-blue-100 px-2 py-1 rounded-md text-[11px] font-semibold transition-colors cursor-pointer"
                        title="Launch Practice Mocks for this topic"
                      >
                        <Target className="w-3 h-3 text-blue-600" />
                        <span>Practice</span>
                      </button>
                    )}
                  </div>
                </div>
              );
            })}
          </div>

          {/* Calculator Quick Reference Card */}
          <div className="rounded-xl border border-amber-300 bg-amber-50/70 p-4">
            <div className="flex items-center justify-between mb-2">
              <div className="flex items-center space-x-2">
                <Calculator className="w-4 h-4 text-amber-700" />
                <h4 className="font-bold text-amber-950 text-xs sm:text-sm">
                  TI BA II Plus Exam Setup & Speed Keystrokes (Secret Sauce pp. 209–220)
                </h4>
              </div>
              <a
                href="/CFA_Level_1_Super_Master_Revision_Compendium.pdf#page=3"
                target="_blank"
                rel="noopener noreferrer"
                className="text-[11px] font-bold text-amber-900 hover:underline inline-flex items-center space-x-1"
              >
                <span>Full Cheat Sheet (p. 3)</span>
                <ExternalLink className="w-3 h-3" />
              </a>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-2 text-xs text-amber-900">
              <div className="bg-white/80 p-2 rounded border border-amber-200">
                <strong>Floating Decimals:</strong> <code className="font-mono text-slate-800">[2nd] [FORMAT] 9 [ENTER]</code>
              </div>
              <div className="bg-white/80 p-2 rounded border border-amber-200">
                <strong>Algebraic Logic:</strong> <code className="font-mono text-slate-800">[2nd] [FORMAT] down to Chn → [2nd] [SET] AOS</code>
              </div>
              <div className="bg-white/80 p-2 rounded border border-amber-200">
                <strong>Annual Compounding:</strong> <code className="font-mono text-slate-800">[2nd] [P/Y] 1 [ENTER]</code>
              </div>
            </div>
          </div>
        </div>

        {/* Modal Footer */}
        <div className="bg-slate-100 p-4 border-t border-slate-200 flex flex-col sm:flex-row items-center justify-between gap-3 shrink-0">
          <span className="text-xs text-slate-500 font-medium text-center sm:text-left">
            All 3 documents (Master Compendium, Formula Sheet, and Schweser Secret Sauce) are stored locally in the app and open immediately.
          </span>
          <button
            onClick={onClose}
            className="w-full sm:w-auto px-5 py-2 rounded-xl bg-slate-800 hover:bg-slate-900 text-white font-bold text-xs transition-colors shadow-xs cursor-pointer"
          >
            Close Revision Center
          </button>
        </div>
      </div>
    </div>
  );
};
