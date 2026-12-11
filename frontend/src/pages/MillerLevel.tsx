import { useEffect, useMemo, useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { ArrowLeft, ArrowRight, Check, Circle, FileText, LockKeyhole, MessageCircle, Paperclip, Send, Sparkles, UserRound, UsersRound } from "lucide-react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { toast } from "sonner";
import { apiGet, apiPost, apiStreamPost } from "@/lib/api";
import BrandHeader from "@/components/BrandHeader";
import CaseConsole from "@/components/CaseConsole";
import { useAuth } from "@clerk/react";
import { latestSession } from "@/lib/account";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { Badge } from "@/components/ui/badge";
import { type AssessmentReport, type CharacterInfo, type MillerMessage, type MillerSession, type MillerStreamEvent, type PublicCase } from "@/lib/decisionLab";

const fallbackCase: PublicCase = {
  title: "The Miller Family",
  subtitle: "Level 1 · Discover",
  intro: "The Millers live in a mainly wooden home near the River Alba. They are concerned about fire, theft, flooding, hurricanes, and their cars. You decide what to investigate and how to balance protection, prevention, savings, and premiums.",
  characters: [
    { id: "mrs_miller", name: "Mrs. Miller", role: "Family host", detail: "Wants a clear, practical protection strategy." },
    { id: "mr_miller", name: "Mr. Miller", role: "Family host", detail: "Ready to discuss the household’s choices." },
    { id: "emma", name: "Emma", role: "Daughter · 18", detail: "A member of the Miller household." },
    { id: "daniel", name: "Daniel", role: "Son · 16", detail: "A member of the Miller household." },
    { id: "sophie", name: "Sophie", role: "Daughter · 13", detail: "A member of the Miller household." },
    { id: "specialists", name: "Specialists", role: "Consultations", detail: "Request an electrician, surveyor, or broker when useful." },
  ],
  opening_facts: ["The family owns a mainly wooden home near the River Alba.", "The family is concerned about fire, theft, flooding, hurricanes, and their cars.", "You may ask questions in any order and request specialist consultations."],
};

const IMG = "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/";
const PHOTOS: Record<string, string> = {
  mrs_miller: `${IMG}abeaf6a8eae2341977db811d6df7a882d888667c3a291410e962d5de07e84bfd.jpeg`,
  mr_miller: `${IMG}0b53258e7cd22b2506ef1a46d042929161a41384be939b70da831039fcc8abe5.jpeg`,
  emma: `${IMG}1df1a4971f73e81f3cef896ea58012ad15c41b6409f8228c5b1e6d31cbf494be.jpeg`,
  daniel: `${IMG}f7d7e39f1373a3a7681b2fbce125e6be22e2fb1072c7ae913666bdc7c129c7ca.jpeg`,
  sophie: `${IMG}cfcaa670ef5dea7a8c98ee9777d6ac045c9c0c6eb2f574cb5087c415284bf285.jpeg`,
  specialists: `${IMG}30e77ce6ac0973012351841c12e921800df49b0376e2736bd5eb4303eddee8b7.jpeg`,
};
const HOUSE = `${IMG}850196a3233cbaca80773d2d1e6d79c227a37f34b4c2c16894c94ebb9c577bdf.jpeg`;

const progressLabels = [
  ["discover", "Discover key risks"],
  ["prevent", "Explore prevention"],
  ["finance", "Discuss financial approach"],
  ["compare", "Compare insurance options"],
  ["recommend", "Make your recommendation"],
] as const;

const discoveredLabels: Record<string, string> = {
  electrical: "Electrical safety",
  roof: "Roof condition",
  flood: "Flood exposure",
  vehicle: "Vehicle use",
  security: "Household security",
  benefits: "Employer benefits",
  finance: "Financial position",
  insurance: "Existing insurance",
  prevention: "Prevention options",
};

function IndependentLevel({ mode }: { mode: "practice" | "decide" }) {
  const practice = mode === "practice";
  return <div data-testid={`miller-${mode}-page`} className="min-h-svh bg-[#f5f8fa] text-[#0b2846]"><BrandHeader /><main><section data-testid={`miller-${mode}-hero`} className="relative overflow-hidden bg-[#08213a] text-white"><div className="absolute inset-0 bg-[radial-gradient(circle_at_80%_20%,rgba(21,197,213,0.22),transparent_32%)]" /><div className="relative mx-auto max-w-[1480px] px-5 py-16 sm:px-8 lg:px-12 lg:py-24"><Link to="/sections/family-underwriting" data-testid={`miller-${mode}-back-link`} className="inline-flex items-center gap-2 text-sm font-semibold text-white/65 hover:text-white"><ArrowLeft size={16} /> Back to Underwriter</Link><div className="mt-12 max-w-3xl"><Badge data-testid={`miller-${mode}-badge`} className="border-white/20 bg-white/10 text-[#65e6e8]">{practice ? "LEVEL 2 · PRACTICE" : "LEVEL 3 · DECIDE"}</Badge><h1 data-testid={`miller-${mode}-title`} className="mt-6 font-heading text-5xl font-semibold tracking-[-0.05em] sm:text-7xl">Level {practice ? "2 · Practice" : "3 · Decide"}</h1><p data-testid={`miller-${mode}-description`} className="mt-6 max-w-2xl text-lg leading-8 text-white/72">{practice ? "Work as a Bellora Mutual junior property underwriter: obtain reliable information, assess improvements, propose terms, and document a defensible decision." : "Step into the Chief Underwriting Officer role: examine catastrophe appetite, reinsurance, capital, and the consequences of a strategic recommendation."}</p></div></div></section><section data-testid={`miller-${mode}-workspace`} className="mx-auto max-w-[1480px] px-5 py-14 sm:px-8 lg:px-12"><CaseConsole section={practice ? "underwriter-practice" : "underwriter-decide"} /></section></main></div>;
}

function MessageBubble({ message }: { message: MillerMessage }) {
  const user = message.role === "user";
  return <div data-testid={`conversation-message-${message.id}`} className={`flex gap-3 ${user ? "justify-end" : "justify-start"}`}><div className={`max-w-[88%] rounded-2xl px-4 py-3 text-sm leading-7 ${user ? "rounded-br-md bg-[#0d96a7] text-white" : "rounded-bl-md border border-[#d9e7eb] bg-white text-[#3c596d] shadow-sm"}`}><div data-testid={`conversation-message-${message.id}-author`} className={`mb-1 text-[10px] font-bold uppercase tracking-[0.14em] ${user ? "text-white/65" : "text-[#0d96a7]"}`}>{message.author}</div><p data-testid={`conversation-message-${message.id}-content`} className="whitespace-pre-wrap">{message.content || "Thinking…"}</p></div></div>;
}

export default function MillerLevel() {
  const { mode = "discover" } = useParams<{ mode: string }>();
  if (mode === "practice" || mode === "decide") return <IndependentLevel mode={mode} />;
  return <DiscoverLevel />;
}

function DiscoverLevel() {
  const queryClient = useQueryClient();
  const navigate = useNavigate();
  const storedSessionId = typeof window !== "undefined" ? localStorage.getItem("nuvia-miller-session") : null;
  const [sessionId, setSessionId] = useState<string | null>(storedSessionId);
  const [liveSession, setLiveSession] = useState<MillerSession | null>(null);
  const [selectedCharacter, setSelectedCharacter] = useState("mrs_miller");
  const [draft, setDraft] = useState("");
  const [recommendation, setRecommendation] = useState("");
  const [assessment, setAssessment] = useState<AssessmentReport | null>(null);
  const [streaming, setStreaming] = useState(false);
  const [conversationError, setConversationError] = useState("");
  const { isSignedIn } = useAuth();
  useEffect(() => { if (isSignedIn && !sessionId) latestSession("miller").then((id) => { if (id) { localStorage.setItem("nuvia-miller-session", id); setSessionId(id); } }).catch(() => undefined); }, [isSignedIn, sessionId]);
  const { data: caseData } = useQuery({ queryKey: ["miller-case"], queryFn: () => apiGet<PublicCase>("/miller/case"), retry: false });
  const { data: savedSession } = useQuery({ queryKey: ["miller-session", sessionId], queryFn: () => apiGet<MillerSession>(`/miller/sessions/${sessionId}`), enabled: Boolean(sessionId && isSignedIn), retry: false });
  const currentSession = liveSession ?? savedSession;
  const millerCase = caseData ?? fallbackCase;

  const createSession = useMutation({ mutationFn: () => apiPost<MillerSession>("/miller/sessions", { level: 1 }), onSuccess: (session) => { localStorage.setItem("nuvia-miller-session", session.id); setSessionId(session.id); setLiveSession(session); setAssessment(null); toast.success("Miller Level 1 started"); } });
  const assessmentMutation = useMutation({ mutationFn: (text: string) => apiPost<AssessmentReport>(`/miller/sessions/${sessionId}/assessment`, { recommendation: text }), onSuccess: (report) => { setAssessment(report); queryClient.invalidateQueries({ queryKey: ["miller-session", sessionId] }); toast.success("Assessment report ready"); } });

  const character = useMemo(() => millerCase.characters.find((item) => item.id === selectedCharacter) ?? millerCase.characters[0], [millerCase.characters, selectedCharacter]);
  const messages = currentSession?.messages ?? [];
  const isStarted = Boolean(currentSession);

  async function sendMessage() {
    if (!sessionId || !draft.trim() || streaming) return;
    const content = draft.trim();
    setDraft("");
    setConversationError("");
    const userMessage: MillerMessage = { id: `local-user-${Date.now()}`, role: "user", author: "You", content, created_at: new Date().toISOString() };
    const assistantMessage: MillerMessage = { id: `local-assistant-${Date.now()}`, role: "assistant", author: "Game Master", content: "", created_at: new Date().toISOString() };
    const base = currentSession ?? savedSession;
    if (!base) return;
    setLiveSession({ ...base, messages: [...base.messages, userMessage, assistantMessage] });
    setStreaming(true);
    try {
      await apiStreamPost<MillerStreamEvent>(`/miller/sessions/${sessionId}/messages`, { content, character: selectedCharacter }, (event) => {
        if (event.type === "delta") setLiveSession((previous) => previous ? { ...previous, messages: previous.messages.map((item) => item.id === assistantMessage.id ? { ...item, content: item.content + event.content } : item) } : previous);
        if (event.type === "complete" && event.session) setLiveSession(event.session);
        if (event.type === "error") setConversationError(event.content);
      });
      queryClient.invalidateQueries({ queryKey: ["miller-session", sessionId] });
    } catch { setConversationError("The conversation could not be reached. Your question was not lost from the visible workspace."); }
    finally {
      setStreaming(false);
      const fresh = await apiGet<MillerSession>(`/miller/sessions/${sessionId}`).catch(() => null);
      if (fresh) setLiveSession(fresh);
    }
  }

  function startNew() { setLiveSession(null); setAssessment(null); setConversationError(""); setSessionId(null); localStorage.removeItem("nuvia-miller-session"); createSession.mutate(); }

  return <div data-testid="miller-discover-page" className="min-h-svh bg-[#f5f8fa] text-[#0b2846]"><BrandHeader /><main><section data-testid="miller-discover-hero" className="relative overflow-hidden bg-[#08213a] text-white"><img data-testid="miller-hero-house-image" src={HOUSE} alt="The Miller family's wooden home by the River Alba" className="absolute inset-0 h-full w-full object-cover" /><div className="absolute inset-0 bg-[linear-gradient(100deg,#08213a_10%,rgba(8,33,58,0.88)_45%,rgba(8,33,58,0.35)_100%)]" /><div data-testid="miller-hero-family-strip" className="absolute right-6 top-8 hidden items-center gap-3 rounded-full border border-white/20 bg-[#08213a]/60 py-2 pl-2 pr-5 backdrop-blur-md lg:flex"><div className="flex -space-x-3">{["mrs_miller", "mr_miller", "emma", "daniel", "sophie"].map((id) => <img key={id} data-testid={`miller-hero-avatar-${id}`} src={PHOTOS[id]} alt="" className="h-10 w-10 rounded-full border-2 border-[#08213a] object-cover" />)}</div><span data-testid="miller-hero-family-label" className="text-xs font-semibold text-white/85">The Millers · River Alba</span></div><div className="relative mx-auto max-w-[1480px] px-5 py-12 sm:px-8 lg:px-12 lg:py-16"><Link to="/sections/family-underwriting" data-testid="miller-back-link" className="inline-flex items-center gap-2 text-sm font-semibold text-white/65 hover:text-white"><ArrowLeft size={16} /> Back to Underwriter</Link><div className="mt-10 grid gap-10 lg:grid-cols-[1fr_0.72fr] lg:items-end"><div><div data-testid="miller-hero-eyebrow" className="flex items-center gap-3 text-xs font-bold uppercase tracking-[0.2em] text-[#65e6e8]"><MessageCircle size={16} /> Game 1 · You are the underwriter</div><h1 data-testid="miller-hero-title" className="mt-5 max-w-3xl font-heading text-5xl font-semibold leading-[1] tracking-[-0.05em] sm:text-7xl">Underwriting<br /><span className="text-[#65e6e8]">for a Family</span></h1><p data-testid="miller-hero-description" className="mt-6 max-w-2xl text-base leading-7 text-white/70">{millerCase.intro}</p></div><div data-testid="miller-level-switcher" className="grid grid-cols-3 gap-2 rounded-2xl border border-white/15 bg-white/10 p-2 backdrop-blur-xl"><Link to="/miller/discover" data-testid="miller-level-discover-link" className="rounded-xl bg-[#15c5d5] px-3 py-3 text-center text-xs font-bold text-[#08213a]">1<br /><span className="text-[10px] uppercase tracking-wider">Discover</span></Link><Link to="/miller/practice" data-testid="miller-level-practice-link" className="rounded-xl px-3 py-3 text-center text-xs font-bold text-white/70 hover:bg-white/10">2<br /><span className="text-[10px] uppercase tracking-wider">Practice</span></Link><Link to="/miller/decide" data-testid="miller-level-decide-link" className="rounded-xl px-3 py-3 text-center text-xs font-bold text-white/70 hover:bg-white/10">3<br /><span className="text-[10px] uppercase tracking-wider">Decide</span></Link></div></div></div></section>

      <section data-testid="miller-workspace" className="mx-auto max-w-[1480px] px-4 py-6 sm:px-8 lg:px-12 lg:py-10"><div data-testid="miller-workspace-grid" className="grid gap-5 xl:grid-cols-[230px_minmax(0,1fr)_260px]"><aside data-testid="miller-character-panel" className="rounded-[1.4rem] border border-[#d8e5eb] bg-white p-4 shadow-sm"><div data-testid="miller-character-panel-heading" className="flex items-center justify-between px-2 pb-4"><div><div data-testid="miller-character-panel-eyebrow" className="text-[10px] font-bold uppercase tracking-[0.18em] text-[#668094]">The Miller family</div><h2 data-testid="miller-character-panel-title" className="mt-1 font-heading text-lg font-semibold">People to speak with</h2></div><UsersRound size={19} className="text-[#0d96a7]" /></div><div data-testid="miller-character-list" className="grid gap-1.5">{millerCase.characters.map((item: CharacterInfo) => <button key={item.id} type="button" data-testid={`miller-character-${item.id}-button`} onClick={() => setSelectedCharacter(item.id)} className={`flex items-center gap-3 rounded-xl p-3 text-left transition-colors duration-200 ${selectedCharacter === item.id ? "bg-[#dff7f8] text-[#0b7280]" : "text-[#526d7e] hover:bg-[#f5f9fa]"}`}><img data-testid={`miller-character-${item.id}-photo`} src={PHOTOS[item.id]} alt={item.name} className={`h-11 w-11 shrink-0 rounded-full object-cover ring-2 ring-offset-2 transition-[box-shadow,transform] duration-200 ${selectedCharacter === item.id ? "scale-105 ring-[#15c5d5]" : "ring-transparent"}`} /><span><span data-testid={`miller-character-${item.id}-name`} className="block text-sm font-bold">{item.name}</span><span data-testid={`miller-character-${item.id}-role`} className="block text-[10px] text-current/65">{item.role}</span></span></button>)}</div><div data-testid="miller-selected-character-card" className="relative mt-4 overflow-hidden rounded-2xl bg-[#0b2846]"><img key={character?.id} data-testid="miller-selected-character-photo" src={PHOTOS[character?.id ?? "mrs_miller"]} alt={character?.name} className="h-44 w-full object-cover object-top animate-in fade-in duration-500" /><div className="absolute inset-0 bg-gradient-to-t from-[#08213a] via-[#08213a]/30 to-transparent" /><div className="absolute bottom-0 p-3 text-white"><div data-testid="miller-selected-character-name" className="font-heading text-sm font-semibold">{character?.name}</div><div data-testid="miller-selected-character-note" className="text-[11px] leading-4 text-white/75">{character?.detail}</div></div></div><div data-testid="miller-consultation-note" className="mt-5 flex gap-2 rounded-xl bg-[#fff7df] p-3 text-xs leading-5 text-[#765b1d]"><Paperclip size={15} className="mt-0.5 shrink-0" /> Ask for an electrician, surveyor, or Clara Rossi when the investigation needs a specialist.</div></aside>

        <div data-testid="miller-conversation-panel" className="flex min-h-[680px] flex-col overflow-hidden rounded-[1.4rem] border border-[#d8e5eb] bg-[#eef5f7] shadow-[0_18px_60px_rgba(11,40,70,0.09)]"><div data-testid="miller-conversation-header" className="flex items-center justify-between gap-4 bg-[#0b2846] px-5 py-4 text-white"><div className="flex items-center gap-3"><div data-testid="miller-conversation-header-icon" className="grid h-9 w-9 place-items-center rounded-xl bg-[#15c5d5] text-[#08213a]"><MessageCircle size={18} /></div><div><div data-testid="miller-conversation-header-title" className="font-heading font-semibold">The Miller Family · Level 1: Discover</div><div data-testid="miller-conversation-header-subtitle" className="text-xs text-white/55">Choose the question. The conversation follows.</div></div></div><Badge data-testid="miller-conversation-status" className="border-[#65e6e8]/30 bg-[#65e6e8]/10 text-[#baf9f9]">{isStarted ? "LIVE" : "READY"}</Badge></div>{!isStarted ? <div data-testid="miller-start-state" className="flex flex-1 flex-col items-center justify-center px-7 py-16 text-center"><div data-testid="miller-start-icon" className="grid h-16 w-16 place-items-center rounded-2xl bg-[#dff7f8] text-[#0d96a7]"><Sparkles size={28} /></div><h2 data-testid="miller-start-title" className="mt-6 font-heading text-3xl font-semibold">Begin your investigation</h2><p data-testid="miller-start-copy" className="mt-3 max-w-md text-sm leading-7 text-[#607989]">Start a fresh Level 1 conversation, or resume the saved Miller case already associated with this browser.</p><div data-testid="miller-start-actions" className="mt-7 flex flex-wrap justify-center gap-3">{!isSignedIn ? <Link to="/sign-in" data-testid="miller-sign-in-to-start" className="inline-flex items-center gap-2 rounded-full bg-[#0b2846] px-6 py-3 font-bold text-white transition-colors duration-200 hover:bg-[#123e60]">Sign in to start <ArrowRight size={16} /></Link> : <><Button data-testid="miller-start-button" onClick={() => createSession.mutate()} disabled={createSession.isPending} className="rounded-full bg-[#0b2846] px-6 py-3 font-bold text-white hover:bg-[#123e60]">{createSession.isPending ? "Opening…" : "Start Level 1"} <ArrowRight size={16} /></Button>{storedSessionId && <Button data-testid="miller-resume-button" variant="outline" onClick={() => setSessionId(storedSessionId)} className="rounded-full border-[#9dbbc5]">Resume saved case</Button>}</>}</div></div> : <><div data-testid="miller-message-list" className="flex-1 space-y-4 overflow-y-auto p-5 sm:p-7">{messages.map((message) => <MessageBubble key={message.id} message={message} />)}{streaming && <div data-testid="miller-streaming-indicator" className="flex items-center gap-2 text-xs font-semibold text-[#0d96a7]"><span className="h-2 w-2 animate-pulse rounded-full bg-[#15c5d5]" /> Game Master is thinking</div>}</div><div data-testid="miller-composer" className="border-t border-[#d5e3e8] bg-white p-4 sm:p-5"><div data-testid="miller-composer-context" className="mb-3 flex items-center gap-2 text-xs font-semibold text-[#668094]"><img data-testid="miller-composer-photo" src={PHOTOS[character?.id ?? "mrs_miller"]} alt="" className="h-6 w-6 rounded-full object-cover" /> Speaking with {character?.name}</div><div className="flex items-end gap-3"><Textarea data-testid="miller-question-input" value={draft} onChange={(event) => setDraft(event.target.value)} onKeyDown={(event) => { if (event.key === "Enter" && !event.shiftKey) { event.preventDefault(); void sendMessage(); } }} placeholder="Ask a question or request information…" className="min-h-[58px] resize-none rounded-2xl border-[#cbdde3] bg-[#fbfdfe] text-sm" /><Button data-testid="miller-send-question-button" onClick={() => void sendMessage()} disabled={!draft.trim() || streaming} size="icon-lg" className="rounded-2xl bg-[#15c5d5] text-[#08213a] hover:bg-[#65e6e8]"><Send size={18} /></Button></div>{conversationError && <p data-testid="miller-conversation-error" className="mt-3 text-xs font-semibold text-[#b44d44]">{conversationError}</p>}<div data-testid="miller-composer-hint" className="mt-3 text-[11px] text-[#8499a4]">Free questioning is encouraged. Try asking about electrical safety, the roof, flood exposure, savings, or insurance options.</div></div></>}</div>

        <aside data-testid="miller-progress-panel" className="space-y-5"><div data-testid="miller-progress-card" className="rounded-[1.4rem] border border-[#d8e5eb] bg-white p-5 shadow-sm"><div className="flex items-center justify-between"><div><div data-testid="miller-progress-eyebrow" className="text-[10px] font-bold uppercase tracking-[0.18em] text-[#668094]">Your progress</div><h2 data-testid="miller-progress-title" className="mt-1 font-heading text-lg font-semibold">Investigation trail</h2></div><span data-testid="miller-progress-count" className="font-mono text-sm font-bold text-[#0d96a7]">{currentSession ? `${Object.values(currentSession.progress).filter(Boolean).length}/5` : "0/5"}</span></div><div data-testid="miller-progress-list" className="mt-5 space-y-3">{progressLabels.map(([key, label]) => { const complete = currentSession?.progress[key] ?? false; return <div key={key} data-testid={`miller-progress-${key}`} className="flex items-center gap-3 text-sm"><span className={`grid h-5 w-5 place-items-center rounded-full border ${complete ? "border-[#15c5d5] bg-[#15c5d5] text-[#08213a]" : "border-[#cbdbe1] text-transparent"}`}>{complete ? <Check size={13} /> : <Circle size={8} fill="currentColor" />}</span><span className={complete ? "font-semibold text-[#31586b]" : "text-[#8396a2]"}>{label}</span></div>; })}</div></div><div data-testid="miller-case-notes-card" className="rounded-[1.4rem] border border-[#d8e5eb] bg-white p-5 shadow-sm"><div className="flex items-center gap-2"><FileText size={17} className="text-[#e0a82d]" /><h2 data-testid="miller-case-notes-title" className="font-heading text-lg font-semibold">Case notes</h2></div><p data-testid="miller-case-notes-copy" className="mt-2 text-xs leading-5 text-[#738894]">Only investigated areas appear here. Hidden facts are not displayed early.</p><div data-testid="miller-discovered-list" className="mt-4 space-y-2">{currentSession?.discovered.length ? currentSession.discovered.map((key) => <div key={key} data-testid={`miller-discovered-${key}`} className="rounded-lg bg-[#f0f8f9] px-3 py-2 text-xs font-semibold text-[#0d7480]">{discoveredLabels[key] ?? key}</div>) : <div data-testid="miller-discovered-empty" className="rounded-lg border border-dashed border-[#c9d9df] px-3 py-3 text-xs leading-5 text-[#8296a1]">Your first discovery will be recorded here.</div>}</div></div></aside>
      </div>

      <section data-testid="miller-recommendation-section" className="mt-6 rounded-[1.4rem] border border-[#d8e5eb] bg-white p-5 shadow-sm sm:p-7"><div className="grid gap-7 lg:grid-cols-[0.8fr_1.2fr] lg:items-start"><div><div data-testid="miller-recommendation-eyebrow" className="text-[10px] font-bold uppercase tracking-[0.18em] text-[#0d96a7]">Mission 5 · Recommend</div><h2 data-testid="miller-recommendation-title" className="mt-3 font-heading text-3xl font-semibold">What would you advise?</h2><p data-testid="miller-recommendation-copy" className="mt-3 max-w-md text-sm leading-7 text-[#627986]">When you are ready, explain your protection, prevention, retention, and insurance choices to Mrs. Miller. Different defensible recommendations are acceptable.</p></div><div data-testid="miller-recommendation-form" className="rounded-2xl bg-[#f5f9fa] p-4 sm:p-5"><Textarea data-testid="miller-recommendation-input" value={recommendation} onChange={(event) => setRecommendation(event.target.value)} placeholder="Write your recommendation and explain the reasoning behind it…" className="min-h-[150px] resize-y border-[#cbdde3] bg-white" /><div className="mt-4 flex flex-wrap items-center justify-between gap-3"><span data-testid="miller-recommendation-helper" className="text-xs text-[#8296a1]">The report evaluates reasoning, not a predetermined answer.</span><Button data-testid="miller-submit-recommendation-button" disabled={!sessionId || recommendation.trim().length < 30 || assessmentMutation.isPending} onClick={() => assessmentMutation.mutate(recommendation)} className="rounded-full bg-[#0b2846] px-5 font-bold text-white hover:bg-[#123e60]">{assessmentMutation.isPending ? "Reviewing…" : "Submit for assessment"} <ArrowRight size={16} /></Button></div></div></div></section>

      {assessment && <section data-testid="miller-assessment-report" className="mt-6 rounded-[1.4rem] border border-[#d8e5eb] bg-[#08213a] p-5 text-white shadow-xl sm:p-8"><div className="flex flex-wrap items-end justify-between gap-4"><div><div data-testid="miller-assessment-eyebrow" className="text-[10px] font-bold uppercase tracking-[0.18em] text-[#65e6e8]">Learning report</div><h2 data-testid="miller-assessment-title" className="mt-2 font-heading text-3xl font-semibold">Your decision, reviewed</h2></div><div data-testid="miller-assessment-total" className="rounded-2xl border border-[#e6b84a]/40 bg-[#e6b84a]/10 px-5 py-3 text-center"><div className="font-mono text-3xl font-bold text-[#e6b84a]">{assessment.total}<span className="text-lg text-white/45"> / 20</span></div><div className="text-[10px] font-bold uppercase tracking-[0.15em] text-white/55">Total score</div></div></div><div data-testid="miller-assessment-dimensions" className="mt-8 grid gap-3 md:grid-cols-2 lg:grid-cols-5">{assessment.dimensions.map((dimension, index) => <div key={dimension.name} data-testid={`miller-assessment-dimension-${index + 1}`} className="rounded-xl border border-white/10 bg-white/5 p-4"><div data-testid={`miller-assessment-dimension-${index + 1}-name`} className="text-xs font-semibold leading-5 text-white/75">{dimension.name}</div><div data-testid={`miller-assessment-dimension-${index + 1}-score`} className="mt-3 font-mono text-2xl font-bold text-[#65e6e8]">{dimension.score}<span className="text-sm text-white/35"> / 4</span></div><p data-testid={`miller-assessment-dimension-${index + 1}-rationale`} className="mt-2 text-[11px] leading-5 text-white/48">{dimension.rationale}</p></div>)}</div><div data-testid="miller-assessment-feedback" className="mt-8 grid gap-6 md:grid-cols-3"><div><h3 data-testid="miller-strengths-title" className="flex items-center gap-2 font-heading font-semibold"><Check size={16} className="text-[#65e6e8]" /> Three strengths</h3><ul data-testid="miller-strengths-list" className="mt-3 space-y-2 text-sm leading-6 text-white/65">{assessment.strengths.map((item, index) => <li key={item} data-testid={`miller-strength-${index + 1}`}>· {item}</li>)}</ul></div><div><h3 data-testid="miller-opportunities-title" className="flex items-center gap-2 font-heading font-semibold"><TargetIcon /> Two opportunities</h3><ul data-testid="miller-opportunities-list" className="mt-3 space-y-2 text-sm leading-6 text-white/65">{assessment.opportunities.map((item, index) => <li key={item} data-testid={`miller-opportunity-${index + 1}`}>· {item}</li>)}</ul></div><div><h3 data-testid="miller-learning-points-title" className="flex items-center gap-2 font-heading font-semibold"><Sparkles size={16} className="text-[#e6b84a]" /> Learning points</h3><ul data-testid="miller-learning-points-list" className="mt-3 space-y-2 text-sm leading-6 text-white/65">{assessment.learning_points.map((item, index) => <li key={item} data-testid={`miller-learning-point-${index + 1}`}>· {item}</li>)}</ul></div></div></section>}
      <div data-testid="miller-save-actions" className="mt-6 flex flex-wrap justify-between gap-3"><Button data-testid="miller-save-exit-button" variant="outline" onClick={() => { if (sessionId) { localStorage.setItem("nuvia-miller-session", sessionId); toast.success("Case saved to your account"); } navigate("/sections/family-underwriting"); }} className="rounded-full border-[#a9c2cb] bg-white">Save & exit</Button><Button data-testid="miller-new-case-button" variant="ghost" onClick={startNew} className="rounded-full text-[#668094]">Start a fresh case</Button></div>
    </section></main></div>;
}

function TargetIcon() { return <span data-testid="miller-opportunity-icon" className="grid h-4 w-4 place-items-center rounded-full border border-[#e6b84a] text-[8px] text-[#e6b84a]">!</span>; }