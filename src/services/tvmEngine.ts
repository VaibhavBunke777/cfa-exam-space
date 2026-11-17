/**
 * TVM (Time Value of Money) Math Engine
 * General equation:
 * PV + PMT * (1 + r * type) * [1 - (1 + r)^(-N)] / r + FV * (1 + r)^(-N) = 0
 * where type = 0 (END) or 1 (BGN), r = (I/Y) / 100 / P_Y
 */

export class TVMEngine {
  /**
   * Computes FV
   */
  static computeFV(n: number, iY: number, pv: number, pmt: number, mode: 'END' | 'BGN' = 'END'): number {
    const r = iY / 100;
    const type = mode === 'BGN' ? 1 : 0;
    
    if (Math.abs(r) < 1e-12) {
      return -(pv + pmt * n);
    }
    
    const factor = Math.pow(1 + r, n);
    const pmtAnnuity = pmt * (1 + r * type) * ((factor - 1) / r);
    const fv = -(pv * factor + pmtAnnuity);
    return fv;
  }

  /**
   * Computes PV
   */
  static computePV(n: number, iY: number, pmt: number, fv: number, mode: 'END' | 'BGN' = 'END'): number {
    const r = iY / 100;
    const type = mode === 'BGN' ? 1 : 0;
    
    if (Math.abs(r) < 1e-12) {
      return -(fv + pmt * n);
    }
    
    const factor = Math.pow(1 + r, n);
    const pmtPresent = pmt * (1 + r * type) * ((1 - 1 / factor) / r);
    const pv = -(fv / factor + pmtPresent);
    return pv;
  }

  /**
   * Computes PMT
   */
  static computePMT(n: number, iY: number, pv: number, fv: number, mode: 'END' | 'BGN' = 'END'): number {
    const r = iY / 100;
    const type = mode === 'BGN' ? 1 : 0;
    
    if (Math.abs(r) < 1e-12) {
      if (n === 0) throw new Error('N cannot be zero');
      return -(pv + fv) / n;
    }
    
    const factor = Math.pow(1 + r, n);
    const denominator = (1 + r * type) * ((1 - 1 / factor) / r);
    const pmt = -(pv + fv / factor) / denominator;
    return pmt;
  }

  /**
   * Computes N
   */
  static computeN(iY: number, pv: number, pmt: number, fv: number, mode: 'END' | 'BGN' = 'END'): number {
    const r = iY / 100;
    const type = mode === 'BGN' ? 1 : 0;
    
    if (Math.abs(r) < 1e-12) {
      if (Math.abs(pmt) < 1e-12) throw new Error('Cannot calculate N when PMT and I/Y are 0');
      return -(pv + fv) / pmt;
    }
    
    const pmtAdj = pmt * (1 + r * type);
    const num = pmtAdj - fv * r;
    const den = pv * r + pmtAdj;
    
    if (den === 0 || num / den <= 0) {
      throw new Error('Invalid TVM inputs for N');
    }
    
    const n = Math.log(num / den) / Math.log(1 + r);
    return n;
  }

  /**
   * Computes I/Y using Newton-Raphson iteration
   */
  static computeIY(n: number, pv: number, pmt: number, fv: number, mode: 'END' | 'BGN' = 'END'): number {
    const type = mode === 'BGN' ? 1 : 0;
    
    // Initial guess
    let r = 0.05;
    const maxIter = 100;
    const tol = 1e-9;
    
    for (let iter = 0; iter < maxIter; iter++) {
      if (r <= -1) r = -0.9999;
      
      const factorInv = Math.pow(1 + r, -n);
      
      let f: number;
      let df: number;
      
      if (Math.abs(r) < 1e-10) {
        f = pv + fv + pmt * n;
        df = -n * fv + pmt * (type * n - n * (n + 1) / 2);
      } else {
        const annuity = (1 + r * type) * (1 - factorInv) / r;
        f = pv + pmt * annuity + fv * factorInv;
        
        // Derivative wrt r
        const dAnnuity = type * (1 - factorInv) / r - (1 + r * type) * (1 - factorInv) / (r * r) + (1 + r * type) * (n * factorInv / (r * (1 + r)));
        df = pmt * dAnnuity - n * fv * factorInv / (1 + r);
      }
      
      if (Math.abs(f) < tol) {
        return r * 100;
      }
      
      if (Math.abs(df) < 1e-14) {
        break;
      }
      
      const nextR = r - f / df;
      if (Math.abs(nextR - r) < tol) {
        return nextR * 100;
      }
      r = nextR;
    }
    
    return r * 100;
  }

  /**
   * Computes Net Present Value (NPV) given discount rate r (%) and cash flows
   */
  static computeNPV(discountRatePct: number, cashFlows: { cf: number; freq: number }[]): number {
    const r = discountRatePct / 100;
    let npv = 0;
    let period = 0;
    
    for (const item of cashFlows) {
      const { cf, freq } = item;
      for (let i = 0; i < freq; i++) {
        npv += cf / Math.pow(1 + r, period);
        period++;
      }
    }
    return npv;
  }

  /**
   * Computes Internal Rate of Return (IRR) given cash flows
   */
  static computeIRR(cashFlows: { cf: number; freq: number }[]): number {
    // Flatten cash flows
    const cfs: number[] = [];
    for (const item of cashFlows) {
      for (let i = 0; i < item.freq; i++) {
        cfs.push(item.cf);
      }
    }

    if (cfs.length < 2) throw new Error('At least two cash flows required');

    let r = 0.1; // initial guess 10%
    const maxIter = 100;
    const tol = 1e-7;

    for (let iter = 0; iter < maxIter; iter++) {
      let npv = 0;
      let dNpv = 0;

      for (let t = 0; t < cfs.length; t++) {
        const disc = Math.pow(1 + r, t);
        npv += cfs[t] / disc;
        if (t > 0) {
          dNpv += -t * cfs[t] / Math.pow(1 + r, t + 1);
        }
      }

      if (Math.abs(npv) < tol) {
        return r * 100;
      }

      if (Math.abs(dNpv) < 1e-12) {
        break;
      }

      const nextR = r - npv / dNpv;
      if (Math.abs(nextR - r) < tol) {
        return nextR * 100;
      }
      r = nextR;
    }

    return r * 100;
  }
}
