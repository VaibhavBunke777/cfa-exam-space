import { Question } from '../types';
import { allMockQuestions } from './seedQuestions';

export const session2Questions: Question[] = allMockQuestions.filter(q => q.session === 2);
