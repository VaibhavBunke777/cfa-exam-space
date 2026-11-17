import { describe, it, expect } from 'vitest';
import { TVMEngine } from '../services/tvmEngine';

describe('TVMEngine', () => {
  it('calculates FV correctly for a 5-year coupon bond investment', () => {
    // PV = -1000, PMT = 50, N = 5, I/Y = 5% -> FV should be 1000
    const fv = TVMEngine.computeFV(5, 5, -1000, 50, 'END');
    expect(Math.round(fv * 100) / 100).toBe(1000);
  });

  it('calculates PV correctly for standard annuity', () => {
    // 5 years, 8% interest, PMT = 1000, FV = 0
    const pv = TVMEngine.computePV(5, 8, 1000, 0, 'END');
    // PV of ordinary annuity = 1000 * (1 - (1.08)^-5)/0.08 = 3992.71
    expect(Math.round(pv * 100) / 100).toBe(-3992.71);
  });

  it('calculates PMT correctly for loan amortization', () => {
    // PV = 100000, N = 30, I/Y = 6%, FV = 0
    const pmt = TVMEngine.computePMT(30, 6, 100000, 0, 'END');
    expect(Math.round(pmt * 100) / 100).toBe(-7264.89);
  });

  it('calculates I/Y correctly using Newton-Raphson', () => {
    // PV = -1000, PMT = 60, FV = 1000, N = 10 -> I/Y must be 6.0%
    const iy = TVMEngine.computeIY(10, -1000, 60, 1000, 'END');
    expect(Math.round(iy * 100) / 100).toBe(6.0);
  });

  it('calculates N correctly', () => {
    // PV = -1000, PMT = 0, FV = 2000, I/Y = 7% (Rule of 72 ~ 10.24 years)
    const n = TVMEngine.computeN(7, -1000, 0, 2000, 'END');
    expect(Math.round(n * 100) / 100).toBe(10.24);
  });

  it('calculates NPV and IRR accurately', () => {
    const cashFlows = [
      { cf: -1000, freq: 1 },
      { cf: 300, freq: 1 },
      { cf: 400, freq: 1 },
      { cf: 400, freq: 1 },
      { cf: 300, freq: 1 },
    ];
    const npv = TVMEngine.computeNPV(10, cashFlows);
    expect(Math.round(npv * 100) / 100).toBe(108.74);

    const irr = TVMEngine.computeIRR(cashFlows);
    expect(Math.round(irr * 100) / 100).toBe(14.90);
  });
});
