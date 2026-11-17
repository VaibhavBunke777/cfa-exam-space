import { ALL_TOPICS, CFATopic, Question, QuestionDifficulty } from '../types';
import { SEED_QUESTIONS } from '../data/seedQuestions';
import { StorageService } from './storageService';

export class QuestionService {
  /**
   * Retrieves all available questions (Seed questions + User custom questions)
   */
  static getAllQuestions(): Question[] {
    const custom = StorageService.getCustomQuestions();
    // Custom questions take precedence or are appended
    const map = new Map<string, Question>();
    SEED_QUESTIONS.forEach(q => map.set(q.id, q));
    custom.forEach(q => map.set(q.id, q));
    return Array.from(map.values());
  }

  /**
   * Filters questions by search, topic, and difficulty
   */
  static filterQuestions(
    query: string,
    topic?: CFATopic | 'ALL',
    difficulty?: QuestionDifficulty | 'ALL'
  ): Question[] {
    let list = this.getAllQuestions();

    if (topic && topic !== 'ALL') {
      list = list.filter(q => q.topic === topic);
    }

    if (difficulty && difficulty !== 'ALL') {
      list = list.filter(q => q.difficulty === difficulty);
    }

    if (query && query.trim().length > 0) {
      const qLower = query.toLowerCase().trim();
      list = list.filter(q =>
        q.id.toLowerCase().includes(qLower) ||
        q.questionText.toLowerCase().includes(qLower) ||
        q.subtopic.toLowerCase().includes(qLower) ||
        q.tags.some(t => t.toLowerCase().includes(qLower))
      );
    }

    return list;
  }

  /**
   * Saves or updates a question in the custom store
   */
  static saveQuestion(question: Question): { success: boolean; error?: string } {
    const validation = this.validateQuestion(question);
    if (!validation.valid) {
      return { success: false, error: validation.error };
    }

    const custom = StorageService.getCustomQuestions();
    const idx = custom.findIndex(q => q.id === question.id);
    if (idx >= 0) {
      custom[idx] = question;
    } else {
      custom.unshift(question);
    }
    StorageService.saveCustomQuestions(custom);
    return { success: true };
  }

  /**
   * Deletes a question from the custom store
   */
  static deleteQuestion(questionId: string): boolean {
    const custom = StorageService.getCustomQuestions();
    const filtered = custom.filter(q => q.id !== questionId);
    StorageService.saveCustomQuestions(filtered);
    return true;
  }

  /**
   * Duplicates a question with a new unique ID
   */
  static duplicateQuestion(questionId: string): Question | null {
    const all = this.getAllQuestions();
    const original = all.find(q => q.id === questionId);
    if (!original) return null;

    const newId = `${original.id}-COPY-${Date.now().toString().slice(-4)}`;
    const duplicate: Question = {
      ...original,
      id: newId,
      subtopic: `${original.subtopic} (Copy)`,
      isSeed: false
    };

    this.saveQuestion(duplicate);
    return duplicate;
  }

  /**
   * Validates a single question according to CFA standards
   */
  static validateQuestion(q: any): { valid: boolean; error?: string } {
    if (!q || typeof q !== 'object') {
      return { valid: false, error: 'Invalid question object' };
    }
    if (!q.id || typeof q.id !== 'string') {
      return { valid: false, error: 'Question ID is required' };
    }
    if (q.session !== 1 && q.session !== 2) {
      return { valid: false, error: 'Session must be 1 or 2' };
    }
    if (!ALL_TOPICS.includes(q.topic)) {
      return { valid: false, error: `Invalid topic: ${q.topic}` };
    }
    if (!['Easy', 'Medium', 'Hard'].includes(q.difficulty)) {
      return { valid: false, error: 'Difficulty must be Easy, Medium, or Hard' };
    }
    if (!q.questionText || typeof q.questionText !== 'string' || q.questionText.trim() === '') {
      return { valid: false, error: 'Question text is required' };
    }
    if (!q.choices || typeof q.choices !== 'object') {
      return { valid: false, error: 'Choices object is required' };
    }
    if (!q.choices.A || !q.choices.B || !q.choices.C) {
      return { valid: false, error: 'Choices must contain exactly A, B, and C' };
    }
    if (!['A', 'B', 'C'].includes(q.correctAnswer)) {
      return { valid: false, error: 'Correct answer must be A, B, or C' };
    }
    if (!q.explanation || typeof q.explanation !== 'string' || q.explanation.trim() === '') {
      return { valid: false, error: 'Explanation is required' };
    }

    return { valid: true };
  }

  /**
   * Imports questions from a JSON string with comprehensive validation
   */
  static importQuestionsJSON(jsonString: string): { importedCount: number; errors: string[] } {
    const errors: string[] = [];
    let parsed: any;
    try {
      parsed = JSON.parse(jsonString);
    } catch (e) {
      return { importedCount: 0, errors: ['Invalid JSON syntax'] };
    }

    const items = Array.isArray(parsed) ? parsed : [parsed];
    const custom = StorageService.getCustomQuestions();
    let imported = 0;

    for (let i = 0; i < items.length; i++) {
      const item = items[i];
      const val = this.validateQuestion(item);
      if (!val.valid) {
        errors.push(`Item ${i + 1} (${item?.id || 'Unknown'}): ${val.error}`);
        continue;
      }

      const q: Question = {
        id: item.id,
        session: item.session,
        topic: item.topic,
        subtopic: item.subtopic || 'General',
        difficulty: item.difficulty,
        questionType: item.questionType || 'standard',
        questionText: item.questionText,
        choices: {
          A: item.choices.A,
          B: item.choices.B,
          C: item.choices.C
        },
        correctAnswer: item.correctAnswer,
        explanation: item.explanation,
        formula: item.formula,
        tableData: item.tableData,
        chartData: item.chartData,
        tags: Array.isArray(item.tags) ? item.tags : [item.topic],
        isSeed: false
      };

      const existingIdx = custom.findIndex(c => c.id === q.id);
      if (existingIdx >= 0) {
        custom[existingIdx] = q;
      } else {
        custom.push(q);
      }
      imported++;
    }

    StorageService.saveCustomQuestions(custom);
    return { importedCount: imported, errors };
  }

  /**
   * Exports question bank to JSON
   */
  static exportQuestionsJSON(filterCustomOnly = false): string {
    const questions = filterCustomOnly
      ? StorageService.getCustomQuestions()
      : this.getAllQuestions();
    return JSON.stringify(questions, null, 2);
  }
}
