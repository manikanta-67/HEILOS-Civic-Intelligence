export type Status = 'Submitted'|'Acknowledged'|'In Progress'|'Resolved'|'Rejected';
export type Priority = 'Low'|'Medium'|'High'|'Critical';
export interface CivicIssue { id:string; title:string; description:string; category:string; priority:Priority; status:Status; location:string; createdAt:string; updatedAt:string; department:string; reporter:string; imageData?:string }
