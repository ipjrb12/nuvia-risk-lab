import { useQuery } from "@tanstack/react-query";
import { ArrowRight, Compass, Layers3, ShieldCheck, Sparkles } from "lucide-react";
import { Link } from "react-router-dom";
import { apiGet } from "@/lib/api";
import BrandHeader from "@/components/BrandHeader";
import { fallbackSections, type SectionInfo } from "@/lib/decisionLab";

const GROUPS = [
  { id: "A", title: "A. Professional Courses", copy: "Develop the judgment required in specialist insurance and risk management roles." },
  { id: "B", title: "B. Leadership & Governance", copy: "Challenge proposals and make balanced decisions at executive and board level." },
  { id: "C", title: "C. Career Decisions", copy: "Consequential professional choices in the context of personal and family priorities." },
  { id: "D", title: "D. Business Cases", copy: "Accessible introductions to practical risk decisions, even without previous insurance experience." },
  { id: "E", title: "E. Entrepreneurship, Innovation & Corporate Strategy", copy: "Lead organizations through growth, transformation and the creation of new business models." },
];

const fetchSections = () => apiGet<SectionInfo[]>("/sections");

export default function Home() {
  const { data } = useQuery({ queryKey: ["sections"], queryFn: fetchSections, retry: false });
  const sections = data ?? fallbackSections;

  return (
    <div data-testid="home-page" className="min-h-svh bg-[#f5f8fa] text-[#0b2846]">
      <BrandHeader />
      <main>
        <section data-testid="home-hero-section" className="relative overflow-hidden bg-[#08213a] text-white">
          <img data-testid="home-hero-image" src="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/be24b7709764a2cd3331312627b12e88f8a00dc65d16261de39a12a32fa20c3a.jpeg" alt="City skyline at dusk beside a river" className="absolute inset-0 h-full w-full object-cover" />
          <div className="absolute inset-0 bg-[linear-gradient(100deg,#08213a_12%,rgba(8,33,58,0.86)_42%,rgba(8,33,58,0.25)_100%)]" />
          <div className="relative mx-auto grid min-h-[590px] max-w-[1480px] items-center gap-12 px-5 py-16 sm:px-8 lg:grid-cols-[0.9fr_1.1fr] lg:px-12 lg:py-20">
            <div data-testid="home-hero-copy" className="relative z-10 max-w-2xl">
              <div data-testid="home-hero-eyebrow" className="mb-6 flex items-center gap-3 text-xs font-bold uppercase tracking-[0.22em] text-[#65e6e8]"><span className="h-px w-10 bg-[#e6b84a]" /> NUVIA INSTITUTE · LEARNING TO THINK ABOUT RISK</div>
              <h1 data-testid="home-hero-title" className="font-heading text-5xl font-semibold leading-[0.98] tracking-[-0.05em] sm:text-7xl">NUVIA<br /><span className="text-[#65e6e8]">Decision Lab</span></h1>
              <p data-testid="home-hero-subtitle" className="mt-7 max-w-xl text-lg leading-8 text-white/72 sm:text-xl">A learning environment for curious minds who want to investigate, challenge assumptions, and make decisions about risk.</p>
              <div data-testid="home-hero-actions" className="mt-9 flex flex-wrap items-center gap-4">
                <a href="#modules" data-testid="home-explore-modules-link" className="group inline-flex items-center gap-3 rounded-full bg-[#e6b84a] px-6 py-3.5 text-sm font-bold text-[#08213a] shadow-xl shadow-[#e6b84a]/20 transition-transform duration-200 hover:-translate-y-0.5">Explore the labs <ArrowRight size={17} className="transition-transform duration-200 group-hover:translate-x-1" /></a>
                <Link to="/miller/discover" data-testid="home-start-miller-link" className="inline-flex items-center gap-2 rounded-full border border-white/25 bg-white/5 px-6 py-3.5 text-sm font-semibold text-white transition-colors duration-200 hover:bg-white/12">Start Miller Level 1 <Sparkles size={16} className="text-[#e6b84a]" /></Link>
              </div>
            </div>
            <div data-testid="home-hero-visual" className="relative self-end rounded-[1.6rem] border border-white/20 bg-[#08213a]/55 p-5 shadow-2xl shadow-black/30 backdrop-blur-xl lg:ml-auto lg:w-[420px]">
              <div className="mb-3 flex items-center justify-between"><p data-testid="home-hero-callout-copy" className="text-xs font-bold uppercase tracking-[0.18em] text-[#65e6e8]">Nineteen labs · five pathways</p><Compass data-testid="home-hero-compass-icon" className="text-[#e6b84a]" size={22} /></div>
              <div data-testid="home-hero-quick-links" className="grid gap-1.5">{GROUPS.map((g) => <a key={g.id} href={`#group-${g.id}`} data-testid={`home-quick-link-group-${g.id.toLowerCase()}`} className="group flex items-center gap-3 rounded-xl px-3 py-3 transition-colors duration-200 hover:bg-white/10"><span className="grid h-7 w-7 place-items-center rounded-lg bg-[#e6b84a]/15 font-mono text-xs font-bold text-[#e6b84a]">{g.id}</span><span className="flex-1"><span className="block text-sm font-semibold text-white/90">{g.title.slice(3)}</span><span className="block text-[11px] text-white/55">{sections.filter((x) => x.group === g.id).length} labs</span></span><ArrowRight size={15} className="text-[#65e6e8] transition-transform duration-200 group-hover:translate-x-1" /></a>)}</div>
            </div>
          </div>
          <div className="absolute bottom-0 left-0 right-0 h-1 bg-gradient-to-r from-[#e6b84a] via-[#15c5d5] to-[#e6b84a]" />
        </section>

        <section id="modules" data-testid="decision-labs-section" className="relative overflow-hidden"><img data-testid="decision-labs-bg-image" src="https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/be24b7709764a2cd3331312627b12e88f8a00dc65d16261de39a12a32fa20c3a.jpeg" alt="" className="pointer-events-none absolute inset-0 h-full w-full object-cover opacity-[0.09]" /><div className="pointer-events-none absolute inset-0 bg-gradient-to-b from-[#f5f8fa] via-[#f5f8fa]/70 to-[#f5f8fa]" /><div className="relative mx-auto max-w-[1480px] px-5 py-20 sm:px-8 lg:px-12">
          <div data-testid="decision-labs-intro" className="mb-10 flex flex-col justify-between gap-5 md:flex-row md:items-end">
            <div><div data-testid="decision-labs-eyebrow" className="text-xs font-bold uppercase tracking-[0.22em] text-[#0d96a7]">Nineteen learning environments</div><h2 data-testid="decision-labs-title" className="mt-3 max-w-2xl font-heading text-4xl font-semibold tracking-[-0.04em] text-[#0b2846] sm:text-5xl">Choose your lens.<br /><span className="text-[#0d96a7]">Follow the question.</span></h2></div>
            <p data-testid="decision-labs-description" className="max-w-md text-sm leading-7 text-[#4a647b]">Each lab gives you a different way to think: conversation, investigation, analysis, strategy, or market comparison.</p>
          </div>
          <div data-testid="decision-labs-grid" className="space-y-14">{GROUPS.map((g) => <div key={g.id} id={`group-${g.id}`} data-testid={`lab-group-${g.id.toLowerCase()}`} className="scroll-mt-24"><div className="mb-5 flex flex-wrap items-end justify-between gap-3 border-b border-[#d8e5eb] pb-3"><h3 data-testid={`lab-group-${g.id.toLowerCase()}-title`} className="font-heading text-xl font-semibold uppercase tracking-[0.08em] text-[#0b2846]">{g.title}</h3><p className="text-sm text-[#587084]">{g.copy}</p></div><div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">{sections.filter((x) => x.group === g.id).map((section) => { const index = sections.indexOf(section); return <Link to={`/sections/${section.slug}`} key={section.slug} data-testid={`section-card-${section.slug}`} className={`group relative min-h-[340px] overflow-hidden rounded-[1.45rem] border border-[#d8e5eb] bg-[#0b2846] shadow-[0_18px_45px_rgba(11,40,70,0.10)] transition-transform duration-300 hover:-translate-y-1 ${""}`}>
              <img data-testid={`section-card-${section.slug}-image`} src={section.image_url} alt="" className="absolute inset-0 h-full w-full object-cover opacity-55 transition-transform duration-500 group-hover:scale-105" />
              <div className="absolute inset-0 bg-gradient-to-t from-[#061b30] via-[#0b2846]/70 to-[#0b2846]/10" />
              <div data-testid={`section-card-${section.slug}-content`} className="relative flex h-full flex-col justify-between p-5 text-white"><div className="flex items-center justify-between"><span data-testid={`section-card-${section.slug}-eyebrow`} className="rounded-full border border-white/20 bg-white/10 px-2.5 py-1 text-[10px] font-bold tracking-[0.16em] text-[#b9f7f7]">{section.eyebrow}</span><span data-testid={`section-card-${section.slug}-number`} className="font-mono text-xs text-white/55">{String(index + 1).padStart(2, "0")}</span></div><div><h3 data-testid={`section-card-${section.slug}-title`} className="font-heading text-xl font-semibold leading-tight">{section.title}</h3><p data-testid={`section-card-${section.slug}-description`} className="mt-3 text-sm leading-6 text-white/70">{section.description}</p><div data-testid={`section-card-${section.slug}-cta`} className="mt-6 flex items-center gap-2 text-sm font-bold text-[#65e6e8]">Open lab <ArrowRight size={16} className="transition-transform duration-200 group-hover:translate-x-1" /></div></div></div>
            </Link>; })}</div></div>)}</div>
        </div>
        </section>

        <section data-testid="home-principles-section" className="border-y border-[#dbe7ec] bg-white">
          <div className="mx-auto grid max-w-[1480px] gap-8 px-5 py-14 sm:px-8 md:grid-cols-3 lg:px-12"><div data-testid="principle-investigate" className="flex gap-4"><ShieldCheck className="mt-1 shrink-0 text-[#0d96a7]" /><div><h3 data-testid="principle-investigate-title" className="font-heading text-lg font-bold">Investigate freely</h3><p data-testid="principle-investigate-copy" className="mt-2 text-sm leading-6 text-[#587084]">There is no single correct path through a complex decision.</p></div></div><div data-testid="principle-evidence" className="flex gap-4"><Layers3 className="mt-1 shrink-0 text-[#e6b84a]" /><div><h3 data-testid="principle-evidence-title" className="font-heading text-lg font-bold">Respect evidence</h3><p data-testid="principle-evidence-copy" className="mt-2 text-sm leading-6 text-[#587084]">Separate facts, assumptions, prevention, and transfer.</p></div></div><div data-testid="principle-reasoning" className="flex gap-4"><Sparkles className="mt-1 shrink-0 text-[#0d96a7]" /><div><h3 data-testid="principle-reasoning-title" className="font-heading text-lg font-bold">Defend your reasoning</h3><p data-testid="principle-reasoning-copy" className="mt-2 text-sm leading-6 text-[#587084]">A defensible recommendation can take more than one form.</p></div></div></div>
        </section>
      </main>
      <footer data-testid="home-footer" className="bg-[#08213a] px-5 py-8 text-center text-xs text-white/55 sm:px-8"><span data-testid="home-footer-copy">NUVIA INSTITUTE · Learning to Think About Risk</span></footer>
    </div>
  );
}
