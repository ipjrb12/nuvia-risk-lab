export interface SectionInfo {
  slug: string;
  title: string;
  eyebrow: string;
  description: string;
  pattern: string;
  image_url: string;
}

export interface CharacterInfo {
  id: string;
  name: string;
  role: string;
  detail: string;
}

export interface PublicCase {
  title: string;
  subtitle: string;
  intro: string;
  characters: CharacterInfo[];
  opening_facts: string[];
}

export interface MillerMessage {
  id: string;
  role: "user" | "assistant";
  author: string;
  content: string;
  created_at: string;
}

export interface MillerProgress {
  discover: boolean;
  prevent: boolean;
  finance: boolean;
  compare: boolean;
  recommend: boolean;
}

export interface MillerSession {
  id: string;
  level: 1;
  status: "active" | "complete";
  messages: MillerMessage[];
  discovered: string[];
  progress: MillerProgress;
  created_at: string;
  updated_at: string;
  recommendation_submitted: boolean;
}

export interface MillerStreamEvent {
  type: "delta" | "complete" | "progress" | "error";
  content: string;
  message?: MillerMessage;
  session?: MillerSession;
}

export interface AssessmentDimension {
  name: string;
  score: number;
  max_score: number;
  rationale: string;
}

export interface AssessmentReport {
  dimensions: AssessmentDimension[];
  total: number;
  strengths: string[];
  opportunities: string[];
  learning_points: string[];
  recommendation: string;
}

export const imageForSection: Record<string, string> = {
  "family-underwriting": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/850196a3233cbaca80773d2d1e6d79c227a37f34b4c2c16894c94ebb9c577bdf.jpeg",
  "family-claims": "https://images.unsplash.com/photo-1567923061072-0153fd896a7e?auto=format&fit=crop&w=1400&q=85",
  "corporate-underwriting": "https://images.unsplash.com/photo-1576731753569-3e93a228048c?auto=format&fit=crop&w=1400&q=85",
  "captive-management": "https://images.unsplash.com/photo-1653987679276-34e7022ea234?auto=format&fit=crop&w=1400&q=85",
  broking: "https://images.unsplash.com/photo-1598203637341-69d7580a1507?auto=format&fit=crop&w=1400&q=85",
};

export const fallbackSections: SectionInfo[] = [
  { slug: "family-underwriting", title: "Underwriting for a Family", eyebrow: "CONVERSATION LAB", description: "Investigate a family’s risks, separate prevention from protection, and defend a thoughtful recommendation.", pattern: "conversation", image_url: imageForSection["family-underwriting"] },
  { slug: "family-claims", title: "Claims Management for a Family", eyebrow: "INVESTIGATION LAB", description: "Trace the evidence, examine coverage, and practise a fair claims decision without a pre-filled case file.", pattern: "investigation", image_url: imageForSection["family-claims"] },
  { slug: "corporate-underwriting", title: "Underwriting for Corporate Business", eyebrow: "ANALYTICS LAB", description: "Explore a structured corporate underwriting workflow with room for operations, exposures, and terms.", pattern: "analytical", image_url: imageForSection["corporate-underwriting"] },
  { slug: "captive-management", title: "Captive Management", eyebrow: "STRATEGY LAB", description: "Map the decisions behind risk retention, transfer, structure, capital, and governance.", pattern: "strategy", image_url: imageForSection["captive-management"] },
  { slug: "broking", title: "Broking", eyebrow: "MARKET LAB", description: "Shape a client brief, compare the market, negotiate trade-offs, and record a placement recommendation.", pattern: "comparison", image_url: imageForSection.broking },
];