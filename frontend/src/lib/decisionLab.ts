export interface SectionInfo {
  slug: string;
  title: string;
  eyebrow: string;
  description: string;
  pattern: string;
  group: string;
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
  "family-claims": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/535d2c6d33618a32ae8ee2e6a2f9e7d2a9806e91a10d30b117767ce374fee03a.jpeg",
  "corporate-underwriting": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/b163697779342731e96cece330eb97a36d6a87e74f985d0badaeb18e94b0f377.jpeg",
  "captive-management": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/8a0c2b6f1a58e99460fa47c5dad6878d19dcbbd66b0db79e40779a703c54f101.jpeg",
  broking: "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/fda341286711a9ec3079c50a6c0859e93de94c98c9e5ea2cac1d13f9b6375a40.jpeg",
};

export const fallbackSections: SectionInfo[] = [
  { slug: "family-underwriting", title: "Underwriting for a Family", eyebrow: "CONVERSATION LAB", description: "Investigate a family’s risks, separate prevention from protection, and defend a thoughtful recommendation.", pattern: "conversation", group: "A", image_url: imageForSection["family-underwriting"] },
  { slug: "family-claims", title: "Claims Management for a Family", eyebrow: "INVESTIGATION LAB", description: "Trace the evidence, examine coverage, and practise a fair claims decision without a pre-filled case file.", pattern: "investigation", group: "A", image_url: imageForSection["family-claims"] },
  { slug: "corporate-underwriting", title: "Underwriting for Corporate Business", eyebrow: "ANALYTICS LAB", description: "Explore a structured corporate underwriting workflow with room for operations, exposures, and terms.", pattern: "analytical", group: "A", image_url: imageForSection["corporate-underwriting"] },
  { slug: "captive-management", title: "Captive Management", eyebrow: "STRATEGY LAB", description: "Map the decisions behind risk retention, transfer, structure, capital, and governance.", pattern: "strategy", group: "A", image_url: imageForSection["captive-management"] },
  { slug: "broking", title: "Broking", eyebrow: "MARKET LAB", description: "Shape a client brief, compare the market, negotiate trade-offs, and record a placement recommendation.", pattern: "comparison", group: "A", image_url: imageForSection.broking },
];