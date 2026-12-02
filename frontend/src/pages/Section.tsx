import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { ArrowLeft, ArrowRight, Briefcase, Building2, Plane, Globe2, ScanSearch, Lightbulb, Rocket, ChefHat, ShieldAlert, Check, ClipboardList, FileSearch, GitCompareArrows, Landmark, LineChart, MessageCircle, Network, Scale, SlidersHorizontal, Target, Users } from "lucide-react";
import { Link, useParams } from "react-router-dom";
import { apiGet } from "@/lib/api";
import BrandHeader from "@/components/BrandHeader";
import { Badge } from "@/components/ui/badge";
import { BrokingWorkspace, CaptiveWorkspace, ClaimsWorkspace, CorporateWorkspace } from "@/components/Workspaces";
import CaseConsole from "@/components/CaseConsole";
import { fallbackSections, type SectionInfo } from "@/lib/decisionLab";

const ICONS = { conversation: MessageCircle, investigation: FileSearch, analytical: SlidersHorizontal, strategy: Network, comparison: GitCompareArrows, board: Users, negotiation: Scale, committee: LineChart, career: Briefcase, business: ChefHat, cyber: ShieldAlert, resilience: Building2, expat: Plane, expansion: Globe2, inspection: ScanSearch, innovation: Lightbulb, venture: Rocket };

const OBJECTIVES: Record<string, string[]> = {
  "family-underwriting": ["Identify and analyse household risks", "Evaluate prevention and retention options", "Compare insurance terms and coverage", "Make and justify a recommendation"],
  "family-claims": ["Understand the claim and its circumstances", "Assess policy coverage and exclusions", "Evaluate the loss and supporting evidence", "Decide on settlement and next steps"],
  "corporate-underwriting": ["Understand the business and its operations", "Identify and assess key risks", "Evaluate risk improvements and controls", "Decide on underwriting terms and conditions"],
  "captive-management": ["Assess the organisation's risk profile", "Evaluate the captive option and structure", "Analyse capital, financing and cost", "Recommend a captive strategy and conditions"],
  ined: ["Understand how a captive creates value for its shareholder", "Ask relevant questions and challenge proposals constructively", "Distinguish board oversight from operational management", "Recognise when specialist advice is needed"],
  "insurer-appetite": ["Examine underwriting appetite, capacity and pricing", "Weigh prevention, coinsurance and reinsurance", "Balance a broker's expectations with insurer discipline", "Defend what terms the insurer can responsibly offer"],
  "ic-market-fall": ["Understand equity volatility and investment policy", "Assess concentration, liquidity and solvency", "Separate market losses from permanent impairment", "Defend a coherent response rather than guess the market"],
  "ic-catastrophe": ["Separate gross loss, net loss and liquidity", "Plan claims payments and their timing", "Use reinsurance recoveries and credit facilities", "Keep the insurer able to pay claims when it matters"],
  "ic-interest-rates": ["Separate market valuation from cash income", "Understand duration, maturities and coupons", "Distinguish interest-rate, credit and liquidity risk", "Start from liabilities, not market headlines"],
  "career-decision": ["Examine strategy, financial strength and culture", "Weigh family considerations and personal priorities", "Test key assumptions before committing", "Decide what to ask, negotiate or walk away from"],
  "restaurant-owner": ["Spot overlooked property, liability and people risks", "Distinguish prevention, insurance and resilience", "Set justified priorities with a limited budget", "Keep the restaurant operating after a setback"],
  "restaurant-cyber": ["Prioritise the first critical steps in an incident", "Use the insurer's specialist assistance", "Communicate with customers accurately and calmly", "Keep essential services running safely"],
  "corporate-risk-manager": ["Build trust and foster mature risk thinking", "Keep risk ownership with operations and governance", "Separate fact, estimate, opinion and confidence", "Know when to act, delegate, wait or stop"],
  "international-assignment": ["Assess family readiness and involve your spouse", "Develop cultural intelligence and language", "Negotiate a clear expatriate mandate", "Lead without authority and respect governance"],
  "claims-expansion": ["Identify classes and adjacent services", "Protect independence and professional identity", "Evaluate technology, acquisitions and partnerships", "Define the evidence needed before investing"],
  "risk-inspection": ["Choose inspection methods by risk and evidence", "Keep engineers responsible for conclusions", "Pilot new services before investing", "Build a network of independent partners"],
  "reimagining-insurer": ["Connect innovation projects into an ecosystem", "Balance investment and mutual identity", "Combine young talent with established managers", "Prepare an executive response and board proposal"],
  "noventis-mga": ["Recognize underserved markets", "Validate a concept with research and brokers", "Assess financial scenarios and investors", "Design governance, succession and culture"],
  broking: ["Understand the client's needs and risk profile", "Compare insurer options and terms", "Negotiate terms, coverage and price", "Recommend and justify the placement"],
};

const FAMILY_STAGES = ["Discover the brief", "Question the people", "Frame the recommendation"];

export default function Section() {
  const { slug = "family-underwriting" } = useParams();
  const { data } = useQuery({ queryKey: ["sections"], queryFn: () => apiGet<SectionInfo[]>("/sections"), retry: false });
  const section = (data ?? fallbackSections).find((item) => item.slug === slug) ?? fallbackSections[0];
  const [stage, setStage] = useState(0);
  const Icon = ICONS[section.pattern as keyof typeof ICONS] ?? Target;
  const family = section.slug === "family-underwriting";
  const objectives = OBJECTIVES[section.slug] ?? [];
  const scrollToWorkspace = () => document.getElementById("workspace")?.scrollIntoView({ behavior: "smooth", block: "start" });

  return (
    <div data-testid="section-page" className="min-h-svh bg-[#f5f8fa] text-[#0b2846]"><BrandHeader /><main>
      <section data-testid="section-hero" className="relative overflow-hidden bg-[#08213a] text-white">
        <img data-testid="section-hero-image" src={section.image_url} alt="" className="absolute inset-0 h-full w-full object-cover opacity-60" />
        <div className="absolute inset-0 bg-gradient-to-r from-[#08213a] via-[#08213a]/85 to-[#08213a]/20" />
        <div className="relative mx-auto grid max-w-[1480px] gap-10 px-5 py-16 sm:px-8 lg:grid-cols-[1fr_0.75fr] lg:items-end lg:px-12 lg:py-24">
          <div data-testid="section-hero-copy">
            <Link to="/#modules" data-testid="section-back-link" className="mb-10 inline-flex items-center gap-2 text-sm font-semibold text-white/65 transition-colors hover:text-white"><ArrowLeft size={16} /> Back to Decision Lab</Link>
            <div data-testid="section-hero-eyebrow" className="mb-5 flex items-center gap-3 text-xs font-bold tracking-[0.2em] text-[#65e6e8]"><Icon size={17} /> {section.eyebrow}</div>
            <h1 data-testid="section-hero-title" className={`max-w-3xl font-heading font-semibold leading-[1.04] tracking-[-0.05em] ${section.title.length > 40 ? "text-4xl sm:text-5xl" : "text-5xl sm:text-7xl"}`}>{section.title}</h1>
            <p data-testid="section-hero-description" className="mt-7 max-w-xl text-lg leading-8 text-white/75">{section.description}</p>
            <div data-testid="section-hero-actions" className="mt-9 flex flex-wrap gap-3">
              {family
                ? <Link to="/miller/discover" data-testid="section-start-miller-link" className="group inline-flex items-center gap-3 rounded-full bg-[#e6b84a] px-6 py-3.5 text-sm font-bold text-[#08213a] transition-transform duration-200 hover:-translate-y-0.5">Start Level 1 <ArrowRight size={17} className="transition-transform group-hover:translate-x-1" /></Link>
                : <button type="button" data-testid="section-open-workspace-button" onClick={scrollToWorkspace} className="group inline-flex items-center gap-3 rounded-full bg-[#e6b84a] px-6 py-3.5 text-sm font-bold text-[#08213a] transition-transform duration-200 hover:-translate-y-0.5">Open the workspace <ArrowRight size={17} className="transition-transform group-hover:translate-x-1" /></button>}
              {family && <button type="button" data-testid="section-preview-button" onClick={scrollToWorkspace} className="inline-flex items-center gap-2 rounded-full border border-white/25 bg-white/5 px-6 py-3.5 text-sm font-semibold text-white transition-colors hover:bg-white/12">See how it works</button>}
            </div>
          </div>
          <div data-testid="section-objectives-card" className="rounded-[1.6rem] border border-white/15 bg-white/95 p-6 text-[#0b2846] shadow-2xl shadow-black/20 backdrop-blur-xl">
            <div data-testid="section-objectives-label" className="text-xs font-bold uppercase tracking-[0.2em] text-[#0d96a7]">Learning objectives</div>
            <ul className="mt-4 space-y-3">{objectives.map((o, i) => <li key={o} data-testid={`section-objective-${i + 1}`} className="flex items-start gap-3 text-sm leading-6 text-[#3f5b6d]"><span className="mt-0.5 grid h-5 w-5 shrink-0 place-items-center rounded-full bg-[#15c5d5] text-[#08213a]"><Check size={12} /></span>{o}</li>)}</ul>
            {family && <div data-testid="section-levels" className="mt-5 grid grid-cols-3 gap-2 border-t border-[#e1eaee] pt-5">{[["discover", "1", "Discover"], ["practice", "2", "Practice"], ["decide", "3", "Decide"]].map(([m, n, l]) => <Link key={m} to={`/miller/${m}`} data-testid={`section-level-${m}-link`} className={`rounded-xl px-2 py-2.5 text-center text-xs font-bold transition-colors ${m === "discover" ? "bg-[#0b2846] text-white" : "bg-[#eef4f6] text-[#3f5b6d] hover:bg-[#dff2f4]"}`}><span className="block font-mono text-[#e0a82d]">{n}</span>{l}</Link>)}</div>}
          </div>
        </div>
        <div className="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-[#e6b84a] via-[#15c5d5] to-[#e6b84a]" />
      </section>

      <section id="workspace" data-testid="section-workspace" className="mx-auto max-w-[1480px] scroll-mt-24 px-5 py-16 sm:px-8 lg:px-12">
        <div data-testid="workspace-heading" className="mb-8 flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
          <div><Badge data-testid="workspace-badge" className="border-[#b8e8eb] bg-[#e5fafb] text-[#0d7480]">LIVE LEARNING EXPERIENCE</Badge><h2 data-testid="workspace-title" className="mt-4 font-heading text-3xl font-semibold tracking-[-0.04em] sm:text-4xl">{family ? "Underwriter’s conversation desk" : `${section.title} workspace`}</h2></div>
          <p data-testid="workspace-note" className="max-w-md text-sm leading-6 text-[#587084]">{family ? "The Miller case is grounded in the uploaded master document. Facts reveal as you investigate." : "Play the live case with AI-voiced characters, then use the analysis tabs to plan your work. Case facts come from the official NUVIA master document and unlock as you investigate."}</p>
        </div>

        {section.slug === "family-claims" && <ClaimsWorkspace image={section.image_url} />}
        {section.slug === "corporate-underwriting" && <CorporateWorkspace image={section.image_url} />}
        {section.slug === "captive-management" && <CaptiveWorkspace />}
        {section.slug === "broking" && <BrokingWorkspace />}
        {!["family-underwriting", "family-claims", "corporate-underwriting", "captive-management", "broking"].includes(section.slug) && <div data-testid="lab-shell" className="overflow-hidden rounded-[1.8rem] border border-[#d8e5eb] bg-white shadow-[0_22px_70px_rgba(11,40,70,0.10)]"><div className="flex items-center gap-3 bg-[#0b2846] px-5 py-4 text-white sm:px-7"><Icon size={18} className="text-[#65e6e8]" /><span data-testid="lab-shell-title" className="font-heading font-semibold">{section.title} — Live simulation</span></div><div className="p-4 sm:p-7"><CaseConsole section={section.slug} /></div></div>}

        {family && <div data-testid="workspace-preview-shell" className="overflow-hidden rounded-[1.8rem] border border-[#d8e5eb] bg-white shadow-[0_22px_70px_rgba(11,40,70,0.10)]">
          <div className="flex flex-wrap items-center justify-between gap-4 bg-[#0b2846] px-5 py-4 text-white sm:px-7"><div className="flex items-center gap-3"><Icon size={18} className="text-[#65e6e8]" /><span data-testid="workspace-preview-topbar-title" className="font-heading font-semibold">How Level 1 works</span></div><Link to="/miller/discover" data-testid="workspace-enter-level-link" className="rounded-full bg-[#15c5d5] px-3.5 py-1.5 text-xs font-bold text-[#08213a] hover:bg-[#65e6e8]">Enter Level 1</Link></div>
          <div className="grid lg:grid-cols-[230px_1fr]">
            <aside className="border-b border-[#d8e5eb] bg-[#f6fafb] p-4 lg:border-b-0 lg:border-r">{FAMILY_STAGES.map((item, index) => <button key={item} type="button" data-testid={`workspace-stage-${index + 1}-button`} onClick={() => setStage(index)} className={`flex w-full items-center gap-3 rounded-xl px-3 py-3 text-left text-sm font-semibold transition-colors duration-200 ${stage === index ? "bg-[#d8f5f6] text-[#0b7280]" : "text-[#5d7485] hover:bg-white"}`}><span className={`grid h-7 w-7 place-items-center rounded-full text-xs ${stage === index ? "bg-[#15c5d5] text-[#08213a]" : "bg-white text-[#7f96a5]"}`}>{index + 1}</span>{item}</button>)}</aside>
            <div className="min-h-[300px] p-5 sm:p-8">
              <div data-testid="workspace-stage-overline" className="text-xs font-bold uppercase tracking-[0.16em] text-[#0d96a7]">Step 0{stage + 1}</div>
              <h3 data-testid="workspace-stage-title" className="mt-2 font-heading text-2xl font-semibold">{FAMILY_STAGES[stage]}</h3>
              <div className="mt-6 grid gap-4 md:grid-cols-2">
                <div className="rounded-2xl border border-[#dbe8ed] bg-[#fbfdfe] p-5"><div className="flex items-center gap-3 text-[#0d96a7]"><ClipboardList size={18} /><span className="text-xs font-bold uppercase tracking-[0.14em]">What you do</span></div><p data-testid="workspace-stage-copy" className="mt-4 text-sm leading-7 text-[#536d7d]">{["Meet the Millers and learn what worries them about their home near the River Alba.", "Question Mrs. and Mr. Miller, Emma, Daniel, Sophie or a specialist — in any order you choose.", "Write your protection, prevention and insurance advice and receive a 20-point learning report."][stage]}</p>{stage < 2 ? <button type="button" data-testid="workspace-stage-next" onClick={() => setStage(stage + 1)} className="mt-5 inline-flex items-center gap-2 text-sm font-bold text-[#0d96a7]">Next step <ArrowRight size={15} /></button> : <Link to="/miller/discover" data-testid="workspace-stage-start" className="mt-5 inline-flex items-center gap-2 text-sm font-bold text-[#0d96a7]">Start Level 1 <ArrowRight size={15} /></Link>}</div>
                <div className="rounded-2xl border border-dashed border-[#b9cbd5] bg-[#f8fbfc] p-5"><div className="flex items-center gap-3 text-[#e0a82d]"><Landmark size={18} /><span className="text-xs font-bold uppercase tracking-[0.14em]">Source control</span></div><p className="mt-4 text-sm leading-7 text-[#536d7d]">Authoritative Miller facts appear only when your investigation makes them relevant.</p></div>
              </div>
            </div>
          </div>
        </div>}
      </section>
    </main><footer data-testid="section-footer" className="bg-[#08213a] px-5 py-8 text-center text-xs text-white/55 sm:px-8">NUVIA INSTITUTE · Decision Lab</footer></div>
  );
}
