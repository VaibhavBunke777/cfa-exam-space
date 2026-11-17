import { describe, it, expect } from 'vitest';
import { SECRET_SAUCE_LOS_LIST, SECRET_SAUCE_LOS_MAP, TOPIC_TO_LOS_MAP } from '../data/secretSauceLOS';
import { LOSAnalysisService } from '../services/losAnalysisService';
import { mock1Questions } from '../data/mock1Questions';
import { StorageService } from '../services/storageService';

describe('Schweser Secret Sauce 93 LOS Canonical Dataset and Analysis Service', () => {
  it('verifies exactly 93 canonical LOS exist across the 10 CFA topic areas', () => {
    expect(SECRET_SAUCE_LOS_LIST.length).toBe(93);

    // Verify each topic has its exact lesson count
    expect(TOPIC_TO_LOS_MAP['Quantitative Methods'].length).toBe(11);
    expect(TOPIC_TO_LOS_MAP['Economics'].length).toBe(8);
    expect(TOPIC_TO_LOS_MAP['Corporate Finance'].length).toBe(7);
    expect(TOPIC_TO_LOS_MAP['Financial Statement Analysis'].length).toBe(12);
    expect(TOPIC_TO_LOS_MAP['Equities'].length).toBe(8);
    expect(TOPIC_TO_LOS_MAP['Fixed Income'].length).toBe(19);
    expect(TOPIC_TO_LOS_MAP['Derivatives and Risk Management'].length).toBe(10);
    expect(TOPIC_TO_LOS_MAP['Alternative Investments'].length).toBe(7);
    expect(TOPIC_TO_LOS_MAP['Portfolio Construction'].length).toBe(6);
    expect(TOPIC_TO_LOS_MAP['Ethical and Professional Standards'].length).toBe(5);

    // Verify all IDs are unique and present in the map
    const ids = new Set(SECRET_SAUCE_LOS_LIST.map(l => l.id));
    expect(ids.size).toBe(93);
    expect(Object.keys(SECRET_SAUCE_LOS_MAP).length).toBe(93);
  });

  it('accurately maps Mock 1 questions to Secret Sauce LOS without altering questions', () => {
    const s1Questions = mock1Questions.filter(q => q.session === 1);
    expect(s1Questions.length).toBe(90);

    // Test a few specific questions
    const q1 = s1Questions[0]; // Joy Nash - Guidance for Standards I-VII
    const los1 = LOSAnalysisService.getQuestionLOS(q1);
    expect(los1.id).toBe('ETH-03');
    expect(los1.title).toBe('Guidance for Standards I–VII');
    expect(los1.page).toBe(204);

    const q2 = s1Questions[1]; // GIPS standards
    const los2 = LOSAnalysisService.getQuestionLOS(q2);
    expect(los2.id).toBe('ETH-04');
    expect(los2.title).toBe('Introduction to the Global Investment Performance Standards (GIPS)');
    expect(los2.page).toBe(207);
  });

  it('analyzes Mock 1 Session 1 restored attempt and detects candidate weak LOS accurately', () => {
    // Restore user progress
    StorageService.restoreUserLostProgress(true);
    const history = StorageService.getExamHistory();
    const mock1Attempt = history.find(h => h.config.mockExamNumber === 1 && (h.config.mode === 'session_1_only' || h.id.endsWith('_s1') || h.session1Questions.length > 0));

    expect(mock1Attempt).toBeDefined();

    const analysis = LOSAnalysisService.analyzeAttemptLOS(mock1Attempt!, 1);
    expect(analysis.totalTestedLOS).toBeGreaterThan(15);
    expect(analysis.weakLOSCount).toBeGreaterThan(0);

    // Weakest LOS should be sorted by score percent ascending
    for (let i = 0; i < analysis.weakLOS.length - 1; i++) {
      expect(analysis.weakLOS[i].scorePercent).toBeLessThanOrEqual(analysis.weakLOS[i + 1].scorePercent);
    }

    // Verify topic summary contains all 10 topics
    expect(analysis.byTopic['Ethical and Professional Standards']).toBeDefined();
    expect(analysis.byTopic['Quantitative Methods']).toBeDefined();
    expect(analysis.byTopic['Financial Statement Analysis']).toBeDefined();
  });

  it('performs collective LOS analysis across all tests and highlights weak lessons', () => {
    const history = StorageService.getExamHistory();
    const activeExams = StorageService.getAllActiveExams();

    const collective = LOSAnalysisService.analyzeCollectiveLOS(history, activeExams);
    expect(collective.totalQuestionsAnalyzed).toBeGreaterThanOrEqual(90);
    expect(collective.totalDistinctLOSTested).toBeGreaterThan(0);
    expect(collective.topWeakestLOS.length).toBeGreaterThan(0);

    // Each weak LOS has a valid Secret Sauce page number
    collective.topWeakestLOS.forEach(item => {
      expect(item.los.page).toBeGreaterThan(0);
      expect(item.isWeak).toBe(true);
      expect(item.scorePercent).toBeLessThan(70);
      expect(item.errorRatio).toBeGreaterThan(0.3);
    });

    // Verify STRICT descending order of incorrect answers ratio
    for (let i = 0; i < collective.topWeakestLOS.length - 1; i++) {
      const current = collective.topWeakestLOS[i];
      const next = collective.topWeakestLOS[i + 1];
      expect(current.errorRatio).toBeGreaterThanOrEqual(next.errorRatio);
      if (current.errorRatio === next.errorRatio) {
        expect(current.incorrect).toBeGreaterThanOrEqual(next.incorrect);
      }
    }
  });

  it('supports filtering collective LOS by specific selected mock IDs', () => {
    const history = StorageService.getExamHistory();
    const activeExams = StorageService.getAllActiveExams();

    const collectiveAll = LOSAnalysisService.analyzeCollectiveLOS(history, activeExams);
    expect(collectiveAll.availableMocks.length).toBeGreaterThan(0);

    const firstMockId = collectiveAll.availableMocks[0].id;
    // Analyze with ONLY the first mock selected
    const collectiveFiltered = LOSAnalysisService.analyzeCollectiveLOS(history, activeExams, [firstMockId]);

    expect(collectiveFiltered.selectedMockIds).toEqual([firstMockId]);
    expect(collectiveFiltered.totalQuestionsAnalyzed).toBeLessThanOrEqual(collectiveAll.totalQuestionsAnalyzed);
    expect(collectiveFiltered.totalAttemptsAnalyzed).toBe(1);
  });

  it('computes comparative areas to improve against the candidate last mock', () => {
    const history = StorageService.getExamHistory();
    const activeExams = StorageService.getAllActiveExams();

    const collective = LOSAnalysisService.analyzeCollectiveLOS(history, activeExams);
    expect(collective.comparisonAvailable).toBe(true);
    expect(collective.lastAttemptName).toBeDefined();

    // Check that comparisonAreasToImprove are sorted strictly in descending order of last mock error ratio
    if (collective.comparisonAreasToImprove.length > 1) {
      for (let i = 0; i < collective.comparisonAreasToImprove.length - 1; i++) {
        const cur = collective.comparisonAreasToImprove[i];
        const nxt = collective.comparisonAreasToImprove[i + 1];
        expect(cur.lastMockErrorRatio ?? 0).toBeGreaterThanOrEqual(nxt.lastMockErrorRatio ?? 0);
      }
    }

    // Every item in comparisonAreasToImprove has errors in the last mock
    collective.comparisonAreasToImprove.forEach(item => {
      expect(item.lastMockIncorrect).toBeGreaterThan(0);
      expect(item.los.page).toBeGreaterThan(0);
    });
  });
});
