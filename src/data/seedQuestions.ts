import { Question } from '../types';
import { mock1Questions } from './mock1Questions';
import { mock2Questions } from './mock2Questions';
import { mock3Questions } from './mock3Questions';
import { mock4Questions } from './mock4Questions';
import { mock5Questions } from './mock5Questions';
import { mock6Questions } from './mock6Questions';
import { mock7Questions } from './mock7Questions';
import { mock8Questions } from './mock8Questions';
import { mock9Questions } from './mock9Questions';
import { mock10Questions } from './mock10Questions';
import { curriculumQuestions } from './curriculumQuestions';

export const allMockQuestions: Question[] = [
  ...mock1Questions,
  ...mock2Questions,
  ...mock3Questions,
  ...mock4Questions,
  ...mock5Questions,
  ...mock6Questions,
  ...mock7Questions,
  ...mock8Questions,
  ...mock9Questions,
  ...mock10Questions,
  ...curriculumQuestions
];

export const SEED_QUESTIONS: Question[] = allMockQuestions;

export const MOCK_1_QUESTIONS: Question[] = mock1Questions;
export const MOCK_2_QUESTIONS: Question[] = mock2Questions;
export const MOCK_3_QUESTIONS: Question[] = mock3Questions;
export const MOCK_4_QUESTIONS: Question[] = mock4Questions;
export const MOCK_5_QUESTIONS: Question[] = mock5Questions;
export const MOCK_6_QUESTIONS: Question[] = mock6Questions;
export const MOCK_7_QUESTIONS: Question[] = mock7Questions;
export const MOCK_8_QUESTIONS: Question[] = mock8Questions;
export const MOCK_9_QUESTIONS: Question[] = mock9Questions;
export const MOCK_10_QUESTIONS: Question[] = mock10Questions;
export const CURRICULUM_QUESTIONS: Question[] = curriculumQuestions;

export {
  mock1Questions,
  mock2Questions,
  mock3Questions,
  mock4Questions,
  mock5Questions,
  mock6Questions,
  mock7Questions,
  mock8Questions,
  mock9Questions,
  mock10Questions,
  curriculumQuestions
};

