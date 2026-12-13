import {describe,it,expect} from 'vitest';import {seed} from './storage';
describe('demo dataset',()=>{it('has unique issue IDs',()=>expect(new Set(seed.map(x=>x.id)).size).toBe(seed.length));it('has valid statuses',()=>expect(seed.every(x=>['Submitted','Acknowledged','In Progress','Resolved','Rejected'].includes(x.status))).toBe(true));});
