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
  user_id?: string | null;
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
  {"slug": "family-underwriting", "title": "Underwriter", "eyebrow": "DISCOVER · PRACTICE · DECIDE", "description": "Explore risk from the perspective of a family adviser, a property underwriter and a chief underwriting officer. Balance prevention, coverage, pricing, retention, catastrophe exposure and reinsurance. Three independent levels: Discover, Practice and Decide.", "pattern": "conversation", "group": "A", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/850196a3233cbaca80773d2d1e6d79c227a37f34b4c2c16894c94ebb9c577bdf.jpeg"},
  {"slug": "corporate-underwriting", "title": "Industrial Property Underwriter", "eyebrow": "LEVEL 2 · PRACTICE", "description": "Assess a multinational cement group’s property and business interruption program. Coordinate specialists, evaluate engineering information, formulate terms and respond to competition while protecting long-term relationships.", "pattern": "analytical", "group": "A", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/b163697779342731e96cece330eb97a36d6a87e74f985d0badaeb18e94b0f377.jpeg"},
  {"slug": "family-claims", "title": "Claims Manager", "eyebrow": "INVESTIGATION LAB", "description": "Follow a household loss from two perspectives: the family adviser and the insurer’s claims manager. Organize emergency assistance, assess coverage, manage reserves and settlement, and balance fairness, speed and resilience.", "pattern": "investigation", "group": "A", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/535d2c6d33618a32ae8ee2e6a2f9e7d2a9806e91a10d30b117767ce374fee03a.jpeg"},
  {"slug": "broking", "title": "Insurance Consultant", "eyebrow": "ADVISORY LAB", "description": "Advise an industrial client while respecting its existing relationships. Investigate its business, identify unmet needs, design services and discuss transparent remuneration. Learn to build trust rather than simply sell insurance.", "pattern": "comparison", "group": "A", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/fda341286711a9ec3079c50a6c0859e93de94c98c9e5ea2cac1d13f9b6375a40.jpeg"},
  {"slug": "captive-management", "title": "Captive Manager", "eyebrow": "STRATEGY LAB", "description": "Manage the risk financing of an international industrial group. Explore property retention, reinsurance, capital, solvency and governance, and make recommendations that support corporate objectives.", "pattern": "strategy", "group": "A", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/8a0c2b6f1a58e99460fa47c5dad6878d19dcbbd66b0db79e40779a703c54f101.jpeg"},
  {"slug": "corporate-risk-manager", "title": "Corporate Risk Manager", "eyebrow": "GROUP RESILIENCE LAB", "description": "Take responsibility for group risk management at ALPINA Industries. Visit subsidiaries, listen to operational leaders and develop a coordinated approach to resilience, risk ownership and risk appetite without imposing unnecessary bureaucracy.", "pattern": "resilience", "group": "A", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/24a6c03b216705a3b8c5429ed7b4a2d00a8330fc76451e22177c182e25c8a39f.jpeg"},
  {"slug": "ined", "title": "INED – Independent Non-Executive Director", "eyebrow": "BOARDROOM LAB", "description": "Prepare to serve on the board of an insurance or reinsurance captive. Through 12 units, explore governance, risk financing, claims, solvency, investments and oversight. Eleven interactive units and a concluding preparation checklist.", "pattern": "board", "group": "B", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/d28b46a23b541a1b7a12a68c63ed171c57b510e034311240468d81b2d72b4cbe.jpeg"},
  {"slug": "insurer-appetite", "title": "Risk Appetite – How Much Risk Can an Insurance Company Take?", "eyebrow": "EXECUTIVE COMMITTEE LAB", "description": "Consider a major new commercial insurance portfolio as a member of an executive committee. Explore risk quality, profitability, capital, prevention, reinsurance and the balance between growth and financial resilience.", "pattern": "negotiation", "group": "B", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/bca4945f2d7180eda1feca7c4af2d2f9e443b5b789f68042e3195b550318da39.jpeg"},
  {"slug": "ic-market-fall", "title": "Investment Committee A – The Stock Market Crisis", "eyebrow": "INVESTMENT COMMITTEE", "description": "Investigate a proposal to increase equity investments and respond to a market decline. Explore diversification, liquidity, policyholder obligations and the discipline of revisiting decisions when circumstances change.", "pattern": "committee", "group": "B", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/0f4bc3ecae1be21254d94db555e258abce5fd8ea49bd22afb97463e9a47f17ad.jpeg"},
  {"slug": "ic-catastrophe", "title": "Investment Committee B – The Catastrophe", "eyebrow": "INVESTMENT COMMITTEE", "description": "Respond to a major hailstorm and the resulting claims obligations. Examine cash requirements, reinsurance recoveries, asset sales and borrowing while coordinating the insurer’s response.", "pattern": "committee", "group": "B", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/840b34806977f6ed114d4b79376d2c6983653ad7f4a4dadc6e36e0ae1eb8f429.jpeg"},
  {"slug": "ic-interest-rates", "title": "Investment Committee C – Interest Rates Rise", "eyebrow": "INVESTMENT COMMITTEE", "description": "Examine the consequences of rising interest rates for an insurer’s bond portfolio. Distinguish market value from cash income, understand credit and liquidity risks, and develop a defensible investment response.", "pattern": "committee", "group": "B", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/9b40fe3f053479915b1b3c206b8270093cb06afc33b3031dafba76e4c43547b7.jpeg"},
  {"slug": "career-decision", "title": "Career Decision – Security or Opportunity?", "eyebrow": "CAREER LAB", "description": "Advise an experienced underwriter considering a move from an established insurer to an AI-focused insurtech. Investigate the opportunity, culture, financial implications and family priorities before making a personal decision.", "pattern": "career", "group": "C", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/ae342c77cce6e54f2b225d83fdca03a38263a90f62a6c81632807b3191766833.jpeg"},
  {"slug": "international-assignment", "title": "The International Assignment – Brazil", "eyebrow": "EXPATRIATE LAB", "description": "Explore an expatriate assignment with an international insurance group. Consider family readiness, language and culture, negotiate the mandate and develop trust with local management while improving cooperation with headquarters.", "pattern": "expat", "group": "C", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/f74917022f0d2e7602431b3ad43b6a749af99032ae7c51ad67166019e9eb4af7.jpeg"},
  {"slug": "restaurant-owner", "title": "Restaurant Owner – Prevention or Insurance?", "eyebrow": "PROTECT YOUR BUSINESS", "description": "Help a restaurant owner allocate limited resources between prevention, insurance and retained risk. Investigate the business, discuss priorities and respond to an unexpected event with an emphasis on continuity.", "pattern": "business", "group": "D", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/650558dc40c76fd72278d23f88effb58b5e81b930cb5b35bffe59622f419238b.jpeg"},
  {"slug": "restaurant-cyber", "title": "Restaurant Owner – Cyber Incident", "eyebrow": "WHAT DO YOU DO FIRST?", "description": "Advise a restaurant facing a cyberattack. Coordinate specialist assistance, protect customers, maintain operations and consider recovery and communication without requiring technical cybersecurity expertise.", "pattern": "cyber", "group": "D", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/aac1ab51a9c2b1c2d99d6148d19a376b4f289b8b9529da734033f8cac665b764.jpeg"},
  {"slug": "claims-expansion", "title": "Claims Management – International Expansion", "eyebrow": "GROWTH STRATEGY LAB", "description": "Lead a Spanish loss adjusting group seeking to expand across Latin America. Explore new services, acquisitions, partnerships, technology, professional independence and management incentives.", "pattern": "expansion", "group": "E", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/32b41dbb090a0fad73c1b3f6d5ee07bfed8db0a2f82b541cca7eafa673dcf905.jpeg"},
  {"slug": "risk-inspection", "title": "Risk Inspection – From Traditional Surveys to Continuous Risk Intelligence", "eyebrow": "TRANSFORMATION LAB", "description": "Develop a Spanish engineering firm into an international risk intelligence business. Evaluate network development, remote inspections, AI, drones and continuous monitoring while preserving professional responsibility.", "pattern": "inspection", "group": "E", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/edd51d41863e6b94d8439219e53a5bf7f0c285f06425f73cbdbe46a1b475eeee.jpeg"},
  {"slug": "reimagining-insurer", "title": "Reimagining the Insurance Company", "eyebrow": "INNOVATION LAB", "description": "Lead a mutual insurer through an innovation experiment involving young talent and established managers. Connect projects into an ecosystem, balance investment and mutual identity, and prepare an executive response and board proposal.", "pattern": "innovation", "group": "E", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/f748bc5ad84f51070f6b239a0d308bb347ac965ea629bef116df03aca35fae9a.jpeg"},
  {"slug": "noventis-mga", "title": "NOVENTIS – Creating a Managing General Agent (MGA)", "eyebrow": "VENTURE LAB", "description": "Co-found a Swiss MGA serving brokers and insurers. Explore market opportunities, delegated authority, technology, financing, partnerships, governance and succession. Build an entrepreneurial culture that remains innovative over time.", "pattern": "venture", "group": "E", "image_url": "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/192ef6593e2b78f0c680a960fa8f00aff346581e1fbe385e072def2a27a18acd.jpeg"},
];