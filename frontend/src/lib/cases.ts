import type { MillerMessage } from "@/lib/decisionLab";

// Mirrors backend/models/cases.py
export interface CaseCharacter { id: string; name: string; role: string; image_url: string }
export interface CaseMission { key: string; label: string }
export interface CaseSummary { id: string; section: string; level: number; level_name: string; title: string }
export interface CaseInfo extends CaseSummary {
  student_role: string;
  intro: string;
  characters: CaseCharacter[];
  opening_facts: string[];
  profile: string[][];
  missions: CaseMission[];
  rubric: string[];
  assessment_mode: "score" | "debrief" | "certificate";
}
export interface RevealedNote { key: string; label: string; facts: string[] }
export interface CaseSession {
  id: string;
  case_id: string;
  user_id?: string | null;
  status: "active" | "complete";
  messages: MillerMessage[];
  discovered: string[];
  notes: RevealedNote[];
  created_at: string;
  updated_at: string;
  recommendation_submitted: boolean;
}
export interface CaseStreamEvent { type: "delta" | "complete" | "error"; content: string; message?: MillerMessage | null; session?: CaseSession | null }
