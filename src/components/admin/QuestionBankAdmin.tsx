import React, { useState, useMemo } from 'react';
import {
  Plus,
  Edit2,
  Trash2,
  Copy,
  Download,
  Upload,
  Search,
  ArrowLeft,
  AlertTriangle,
  X,
  FileCode
} from 'lucide-react';
import { ALL_TOPICS, CFATopic, ChoiceKey, Question, QuestionDifficulty } from '../../types';
import { QuestionService } from '../../services/questionService';

interface QuestionBankAdminProps {
  onBackToHome: () => void;
}

export const QuestionBankAdmin: React.FC<QuestionBankAdminProps> = ({ onBackToHome }) => {
  const [questions, setQuestions] = useState<Question[]>(() => QuestionService.getAllQuestions());
  const [searchQuery, setSearchQuery] = useState<string>('');
  const [selectedTopic, setSelectedTopic] = useState<CFATopic | 'ALL'>('ALL');
  const [selectedDifficulty, setSelectedDifficulty] = useState<QuestionDifficulty | 'ALL'>('ALL');

  // Modal editor state
  const [isEditorOpen, setIsEditorOpen] = useState<boolean>(false);
  const [editingQuestion, setEditingQuestion] = useState<Partial<Question> | null>(null);
  const [editorError, setEditorError] = useState<string | null>(null);

  // Import modal state
  const [isImportOpen, setIsImportOpen] = useState<boolean>(false);
  const [importJsonText, setImportJsonText] = useState<string>('');
  const [importResult, setImportResult] = useState<{ importedCount: number; errors: string[] } | null>(null);

  const refreshQuestions = () => {
    setQuestions(QuestionService.getAllQuestions());
  };

  const filteredQuestions = useMemo(() => {
    return questions.filter(q => {
      if (selectedTopic !== 'ALL' && q.topic !== selectedTopic) return false;
      if (selectedDifficulty !== 'ALL' && q.difficulty !== selectedDifficulty) return false;
      if (searchQuery.trim().length > 0) {
        const query = searchQuery.toLowerCase().trim();
        const matchesId = q.id.toLowerCase().includes(query);
        const matchesText = q.questionText.toLowerCase().includes(query);
        const matchesSubtopic = q.subtopic.toLowerCase().includes(query);
        if (!matchesId && !matchesText && !matchesSubtopic) return false;
      }
      return true;
    });
  }, [questions, selectedTopic, selectedDifficulty, searchQuery]);

  const handleOpenAdd = () => {
    setEditingQuestion({
      id: `CUSTOM-${Date.now().toString().slice(-4)}`,
      session: 1,
      topic: 'Ethical and Professional Standards',
      subtopic: 'General Concept',
      difficulty: 'Medium',
      questionType: 'standard',
      questionText: '',
      choices: { A: '', B: '', C: '' },
      correctAnswer: 'A',
      explanation: '',
      tags: ['Custom']
    });
    setEditorError(null);
    setIsEditorOpen(true);
  };

  const handleOpenEdit = (q: Question) => {
    setEditingQuestion({ ...q });
    setEditorError(null);
    setIsEditorOpen(true);
  };

  const handleDelete = (id: string) => {
    if (window.confirm(`Are you sure you want to delete question ${id}?`)) {
      QuestionService.deleteQuestion(id);
      refreshQuestions();
    }
  };

  const handleDuplicate = (id: string) => {
    const dup = QuestionService.duplicateQuestion(id);
    if (dup) {
      refreshQuestions();
    }
  };

  const handleSaveQuestion = () => {
    if (!editingQuestion) return;
    const res = QuestionService.saveQuestion(editingQuestion as Question);
    if (!res.success) {
      setEditorError(res.error || 'Failed to save question');
    } else {
      setIsEditorOpen(false);
      setEditingQuestion(null);
      refreshQuestions();
    }
  };

  const handleExportJSON = () => {
    const jsonStr = QuestionService.exportQuestionsJSON(false);
    const blob = new Blob(JSON.parse(JSON.stringify([jsonStr])), { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `cfa_level1_question_bank_${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleImportSubmit = () => {
    if (!importJsonText.trim()) return;
    const res = QuestionService.importQuestionsJSON(importJsonText);
    setImportResult(res);
    if (res.importedCount > 0) {
      refreshQuestions();
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 py-8 px-4 sm:px-6 lg:px-8 text-slate-900">
      <div className="mx-auto max-w-6xl space-y-6">
        {/* Header Bar */}
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 bg-white p-6 rounded-xl border border-slate-300 shadow-2xs">
          <div className="flex items-center space-x-3">
            <button
              onClick={onBackToHome}
              className="rounded-lg border border-slate-300 bg-white p-2 text-slate-600 hover:bg-slate-50 hover:text-slate-900 transition-colors"
              title="Return Home"
            >
              <ArrowLeft className="w-5 h-5" />
            </button>
            <div>
              <h1 className="text-xl font-bold text-slate-900 sm:text-2xl">
                Question Bank Administration
              </h1>
              <p className="text-xs text-slate-500">
                Manage, edit, export, and import CFA Level I examination items
              </p>
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <button
              onClick={handleExportJSON}
              className="flex items-center space-x-1.5 rounded-lg border border-slate-300 bg-white px-3 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50"
            >
              <Download className="w-4 h-4 text-slate-500" />
              <span>Export JSON</span>
            </button>
            <button
              onClick={() => {
                setImportJsonText('');
                setImportResult(null);
                setIsImportOpen(true);
              }}
              className="flex items-center space-x-1.5 rounded-lg border border-slate-300 bg-white px-3 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50"
            >
              <Upload className="w-4 h-4 text-slate-500" />
              <span>Import JSON</span>
            </button>
            <button
              onClick={handleOpenAdd}
              className="flex items-center space-x-1.5 rounded-lg bg-blue-600 px-4 py-2 text-xs font-bold text-white shadow-sm hover:bg-blue-700"
            >
              <Plus className="w-4 h-4" />
              <span>Add Question</span>
            </button>
          </div>
        </div>

        {/* Filter and Search Bar */}
        <div className="rounded-xl border border-slate-300 bg-white p-4 shadow-2xs space-y-3">
          <div className="flex flex-col sm:flex-row gap-3">
            <div className="relative flex-1">
              <Search className="absolute left-3 top-2.5 w-4 h-4 text-slate-400" />
              <input
                type="text"
                placeholder="Search by ID, keyword, concept, or tag..."
                value={searchQuery}
                onChange={e => setSearchQuery(e.target.value)}
                className="w-full rounded-lg border border-slate-300 bg-slate-50/50 pl-9 pr-3 py-1.5 text-xs text-slate-900 placeholder:text-slate-400 focus:border-blue-500 focus:bg-white focus:outline-hidden"
              />
            </div>

            <select
              value={selectedTopic}
              onChange={e => setSelectedTopic(e.target.value as CFATopic | 'ALL')}
              className="rounded-lg border border-slate-300 bg-slate-50/50 px-3 py-1.5 text-xs text-slate-800 focus:border-blue-500 focus:bg-white focus:outline-hidden"
            >
              <option value="ALL">All 10 CFA Topics</option>
              {ALL_TOPICS.map(t => (
                <option key={t} value={t}>{t}</option>
              ))}
            </select>

            <select
              value={selectedDifficulty}
              onChange={e => setSelectedDifficulty(e.target.value as QuestionDifficulty | 'ALL')}
              className="rounded-lg border border-slate-300 bg-slate-50/50 px-3 py-1.5 text-xs text-slate-800 focus:border-blue-500 focus:bg-white focus:outline-hidden"
            >
              <option value="ALL">All Difficulties</option>
              <option value="Easy">Easy</option>
              <option value="Medium">Medium</option>
              <option value="Hard">Hard</option>
            </select>
          </div>

          <div className="text-xs text-slate-500 font-mono flex justify-between">
            <span>Showing {filteredQuestions.length} of {questions.length} total questions</span>
          </div>
        </div>

        {/* Question List Table */}
        <div className="rounded-xl border border-slate-300 bg-white overflow-hidden shadow-2xs">
          <div className="overflow-x-auto">
            <table className="w-full text-left text-sm text-slate-800">
              <thead className="border-b border-slate-200 bg-slate-50 text-xs font-semibold text-slate-600">
                <tr>
                  <th className="px-4 py-3">ID</th>
                  <th className="px-4 py-3">Session</th>
                  <th className="px-4 py-3">Topic & Subtopic</th>
                  <th className="px-4 py-3">Difficulty</th>
                  <th className="px-4 py-3">Correct Ans</th>
                  <th className="px-4 py-3 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 text-xs">
                {filteredQuestions.map(q => (
                  <tr key={q.id} className="hover:bg-slate-50">
                    <td className="px-4 py-3 font-mono font-bold text-slate-900">{q.id}</td>
                    <td className="px-4 py-3 font-mono text-slate-600">S{q.session}</td>
                    <td className="px-4 py-3">
                      <div className="font-semibold text-slate-900">{q.topic}</div>
                      <div className="text-[11px] text-slate-500 truncate max-w-md">{q.subtopic}</div>
                    </td>
                    <td className="px-4 py-3">
                      <span className={`rounded px-2 py-0.5 text-[10px] font-semibold ${
                        q.difficulty === 'Easy'
                          ? 'bg-emerald-50 text-emerald-700'
                          : q.difficulty === 'Hard'
                          ? 'bg-purple-50 text-purple-700'
                          : 'bg-blue-50 text-blue-700'
                      }`}>
                        {q.difficulty}
                      </span>
                    </td>
                    <td className="px-4 py-3 font-mono font-bold text-emerald-700">{q.correctAnswer}</td>
                    <td className="px-4 py-3 text-right space-x-1 whitespace-nowrap">
                      <button
                        onClick={() => handleDuplicate(q.id)}
                        className="rounded p-1.5 text-slate-500 hover:bg-slate-100 hover:text-slate-800"
                        title="Duplicate Question"
                      >
                        <Copy className="w-3.5 h-3.5" />
                      </button>
                      <button
                        onClick={() => handleOpenEdit(q)}
                        className="rounded p-1.5 text-blue-600 hover:bg-blue-50"
                        title="Edit Question"
                      >
                        <Edit2 className="w-3.5 h-3.5" />
                      </button>
                      <button
                        onClick={() => handleDelete(q.id)}
                        className="rounded p-1.5 text-rose-600 hover:bg-rose-50"
                        title="Delete Question"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Modal: Question Editor (Add / Edit) */}
        {isEditorOpen && editingQuestion && (
          <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/70 p-4 backdrop-blur-xs overflow-y-auto">
            <div className="w-full max-w-2xl rounded-xl border border-slate-300 bg-white p-6 shadow-2xl my-8 text-slate-900 max-h-[90vh] overflow-y-auto">
              <div className="flex items-center justify-between border-b border-slate-200 pb-3 mb-4">
                <h2 className="text-base font-bold text-slate-900">
                  {editingQuestion.isSeed === false ? 'Edit Custom Question' : 'Create / Edit Exam Item'}
                </h2>
                <button onClick={() => setIsEditorOpen(false)} className="text-slate-400 hover:text-slate-700">
                  <X className="w-5 h-5" />
                </button>
              </div>

              {editorError && (
                <div className="mb-4 rounded bg-rose-50 p-3 text-xs text-rose-700 border border-rose-200 flex items-center space-x-2">
                  <AlertTriangle className="w-4 h-4 shrink-0" />
                  <span>{editorError}</span>
                </div>
              )}

              <div className="space-y-4 text-xs">
                <div className="grid grid-cols-3 gap-3">
                  <div>
                    <label className="block font-bold text-slate-700 mb-1">ID</label>
                    <input
                      type="text"
                      value={editingQuestion.id || ''}
                      onChange={e => setEditingQuestion(prev => ({ ...prev, id: e.target.value }))}
                      className="w-full rounded border border-slate-300 p-2 font-mono"
                    />
                  </div>
                  <div>
                    <label className="block font-bold text-slate-700 mb-1">Session</label>
                    <select
                      value={editingQuestion.session || 1}
                      onChange={e => setEditingQuestion(prev => ({ ...prev, session: parseInt(e.target.value) as 1 | 2 }))}
                      className="w-full rounded border border-slate-300 p-2"
                    >
                      <option value={1}>Session 1</option>
                      <option value={2}>Session 2</option>
                    </select>
                  </div>
                  <div>
                    <label className="block font-bold text-slate-700 mb-1">Difficulty</label>
                    <select
                      value={editingQuestion.difficulty || 'Medium'}
                      onChange={e => setEditingQuestion(prev => ({ ...prev, difficulty: e.target.value as QuestionDifficulty }))}
                      className="w-full rounded border border-slate-300 p-2"
                    >
                      <option value="Easy">Easy</option>
                      <option value="Medium">Medium</option>
                      <option value="Hard">Hard</option>
                    </select>
                  </div>
                </div>

                <div>
                  <label className="block font-bold text-slate-700 mb-1">Topic</label>
                  <select
                    value={editingQuestion.topic || ALL_TOPICS[0]}
                    onChange={e => setEditingQuestion(prev => ({ ...prev, topic: e.target.value as CFATopic }))}
                    className="w-full rounded border border-slate-300 p-2"
                  >
                    {ALL_TOPICS.map(t => (
                      <option key={t} value={t}>{t}</option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="block font-bold text-slate-700 mb-1">Subtopic</label>
                  <input
                    type="text"
                    value={editingQuestion.subtopic || ''}
                    onChange={e => setEditingQuestion(prev => ({ ...prev, subtopic: e.target.value }))}
                    className="w-full rounded border border-slate-300 p-2"
                  />
                </div>

                <div>
                  <label className="block font-bold text-slate-700 mb-1">Question Text</label>
                  <textarea
                    rows={4}
                    value={editingQuestion.questionText || ''}
                    onChange={e => setEditingQuestion(prev => ({ ...prev, questionText: e.target.value }))}
                    className="w-full rounded border border-slate-300 p-2 leading-relaxed"
                  />
                </div>

                {/* Choices A, B, C */}
                <div className="space-y-2">
                  <div className="font-bold text-slate-700">Answer Choices (Exactly 3)</div>
                  {(['A', 'B', 'C'] as ChoiceKey[]).map(key => (
                    <div key={key} className="flex items-start space-x-2">
                      <span className="font-mono font-bold w-6 pt-2">{key}:</span>
                      <input
                        type="text"
                        value={editingQuestion.choices?.[key] || ''}
                        onChange={e => {
                          const val = e.target.value;
                          setEditingQuestion(prev => ({
                            ...prev,
                            choices: { ...prev?.choices, [key]: val } as any
                          }));
                        }}
                        className="flex-1 rounded border border-slate-300 p-2"
                      />
                    </div>
                  ))}
                </div>

                <div>
                  <label className="block font-bold text-slate-700 mb-1">Correct Answer</label>
                  <select
                    value={editingQuestion.correctAnswer || 'A'}
                    onChange={e => setEditingQuestion(prev => ({ ...prev, correctAnswer: e.target.value as ChoiceKey }))}
                    className="w-32 rounded border border-slate-300 p-2 font-mono font-bold"
                  >
                    <option value="A">Option A</option>
                    <option value="B">Option B</option>
                    <option value="C">Option C</option>
                  </select>
                </div>

                <div>
                  <label className="block font-bold text-slate-700 mb-1">Explanation & Method</label>
                  <textarea
                    rows={3}
                    value={editingQuestion.explanation || ''}
                    onChange={e => setEditingQuestion(prev => ({ ...prev, explanation: e.target.value }))}
                    className="w-full rounded border border-slate-300 p-2"
                  />
                </div>
              </div>

              <div className="mt-6 flex justify-end space-x-2 border-t border-slate-200 pt-4">
                <button
                  onClick={() => setIsEditorOpen(false)}
                  className="rounded-lg border border-slate-300 px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50"
                >
                  Cancel
                </button>
                <button
                  onClick={handleSaveQuestion}
                  className="rounded-lg bg-blue-600 px-5 py-2 text-xs font-bold text-white hover:bg-blue-700 shadow-sm"
                >
                  Save Question
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Modal: JSON Importer */}
        {isImportOpen && (
          <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/70 p-4 backdrop-blur-xs">
            <div className="w-full max-w-xl rounded-xl border border-slate-300 bg-white p-6 shadow-2xl text-slate-900">
              <div className="flex items-center justify-between border-b border-slate-200 pb-3 mb-4">
                <h2 className="text-base font-bold text-slate-900 flex items-center space-x-2">
                  <FileCode className="w-5 h-5 text-blue-600" />
                  <span>Import Questions from JSON</span>
                </h2>
                <button onClick={() => setIsImportOpen(false)} className="text-slate-400 hover:text-slate-700">
                  <X className="w-5 h-5" />
                </button>
              </div>

              <p className="text-xs text-slate-600 mb-3">
                Paste valid CFA Level I JSON array. Each object must contain: id, session (1|2), topic, difficulty, questionText, choices (A, B, C), correctAnswer (A|B|C), and explanation.
              </p>

              <textarea
                rows={8}
                value={importJsonText}
                onChange={e => setImportJsonText(e.target.value)}
                placeholder='[{"id":"CUST-001","session":1,"topic":"Corporate Finance","subtopic":"WACC","difficulty":"Medium","questionText":"...","choices":{"A":"...","B":"...","C":"..."},"correctAnswer":"B","explanation":"...","tags":["WACC"]}]'
                className="w-full rounded-lg border border-slate-300 p-2.5 font-mono text-xs text-slate-800 bg-slate-50"
              />

              {importResult && (
                <div className={`mt-3 rounded p-3 text-xs ${
                  importResult.errors.length === 0 ? 'bg-emerald-50 text-emerald-800 border border-emerald-200' : 'bg-amber-50 text-amber-900 border border-amber-200'
                }`}>
                  <div className="font-bold">
                    Successfully imported {importResult.importedCount} question(s).
                  </div>
                  {importResult.errors.length > 0 && (
                    <ul className="mt-1 list-disc list-inside space-y-0.5 text-[11px] text-rose-700">
                      {importResult.errors.slice(0, 5).map((err, i) => (
                        <li key={i}>{err}</li>
                      ))}
                    </ul>
                  )}
                </div>
              )}

              <div className="mt-5 flex justify-end space-x-2 border-t border-slate-200 pt-3">
                <button
                  onClick={() => setIsImportOpen(false)}
                  className="rounded-lg border border-slate-300 px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-50"
                >
                  Close
                </button>
                <button
                  onClick={handleImportSubmit}
                  className="rounded-lg bg-blue-600 px-5 py-2 text-xs font-bold text-white hover:bg-blue-700 shadow-sm"
                >
                  Import Questions
                </button>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
