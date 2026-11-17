import { Question } from '../types';
import { allMockQuestions } from './seedQuestions';

export const session1Questions: Question[] = allMockQuestions.filter(q => q.session === 1);
