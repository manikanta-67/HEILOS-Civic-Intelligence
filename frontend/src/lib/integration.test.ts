import {describe,it,expect} from 'vitest';
import {classifyIssue,scorePriority,validateIssue,findDuplicate,summarize} from './engine';
import type {CivicIssue} from '../types';

describe('civic report processing integration',()=>{
  it('processes an intake from classification through validation and duplicate review',()=>{
    const input={title:'Urgent pothole near school',description:'A dangerous pothole is blocking the main road outside a school.',location:'Ward 4 · Main Road'};
    const category=classifyIssue(`${input.title} ${input.description}`);
    const priority=scorePriority(`${input.title} ${input.description}`);
    expect(category).toBe('Roads & Transport');expect(priority).toBe('Critical');expect(validateIssue({...input,category,priority})).toEqual([]);
    const existing:CivicIssue={id:'CIV-1',...input,category,priority,status:'Submitted',createdAt:'2026-01-01',updatedAt:'2026-01-01',department:'Roads',reporter:'Resident'};
    expect(findDuplicate({title:input.title,location:input.location,category},[existing])).toBe(existing);
    expect(summarize([existing])).toMatchObject({total:1,open:1,critical:1});
  });
});
