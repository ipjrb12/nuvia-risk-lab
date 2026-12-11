import { useEffect, useState } from "react";
import { useMutation, useQuery } from "@tanstack/react-query";
import { ArrowRight, Check, Circle, FileText, MessageCircle, RotateCcw, Send, Sparkles } from "lucide-react";
import { toast } from "sonner";
import { apiGet, apiPost, apiStreamPost } from "@/lib/api";
import type { AssessmentReport, MillerMessage } from "@/lib/decisionLab";
import type { CaseCharacter, CaseInfo, CaseSession, CaseStreamEvent, CaseSummary } from "@/lib/cases";
import { Button } from "@/components/ui/button";
import { useAuth } from "@clerk/react";
import { Link } from "react-router-dom";
import { latestSession } from "@/lib/account";
import { Textarea } from "@/components/ui/textarea";

const AVATAR_COLORS = ["#0d96a7", "#0b2846", "#c28a1d", "#3a7ca5", "#2f6f5e", "#7a4f9a", "#b4574a", "#45627a"];
const initials = (name: string) => name.split(" ").map((w) => w[0]).slice(0, 2).join("").toUpperCase();

export function useSectionCases(section: string) {
  return useQuery({ queryKey: ["cases", section], queryFn: () => apiGet<CaseSummary[]>(`/cases?section=${section}`) });
}

export function CaseProfile({ section }: { section: string }) {
  const { data: list } = useSectionCases(section);
  const first = list?.[0]?.id;
  const { data } = useQuery({ queryKey: ["case", first], queryFn: () => apiGet<CaseInfo>(`/cases/${first}`), enabled: Boolean(first) });
  if (!data) return <div data-testid="case-profile-loading" className="h-40 animate-pulse rounded-xl bg-[#eef4f6]" />;
  return (
    <div data-testid="case-profile" className="grid gap-px overflow-hidden rounded-xl border border-[#dbe8ed] bg-[#dbe8ed] sm:grid-cols-2">
      {data.profile.map(([label, value], i) => <div key={label} data-testid={`case-profile-row-${i}`} className="flex flex-col gap-0.5 bg-white px-4 py-3"><span className="text-[11px] font-bold uppercase tracking-[0.1em] text-[#7f96a5]">{label}</span><span className="text-sm font-semibold text-[#0b2846]">{value}</span></div>)}
    </div>
  );
}

function Bubble({ m, chars }: { m: MillerMessage; chars: CaseCharacter[] }) {
  const user = m.role === "user";
  const speaker = user ? undefined : chars.find((c) => m.content.trimStart().startsWith(`${c.name}:`) || m.content.trimStart().startsWith(c.name));
  return <div data-testid={`case-message-${m.id}`} className={`flex items-end gap-2 ${user ? "justify-end" : "justify-start"}`}>{!user && (speaker?.image_url ? <img data-testid="case-message-speaker-photo" src={speaker.image_url} alt={speaker.name} className="h-8 w-8 shrink-0 rounded-full object-cover shadow-sm" /> : <span className="grid h-8 w-8 shrink-0 place-items-center rounded-full bg-[#0b2846] text-[#65e6e8]"><Sparkles size={14} /></span>)}<div className={`max-w-[85%] rounded-2xl px-4 py-3 text-sm leading-7 ${user ? "rounded-br-md bg-[#0d96a7] text-white" : "rounded-bl-md border border-[#d9e7eb] bg-white text-[#3c596d] shadow-sm"}`}><div className={`mb-1 text-[10px] font-bold uppercase tracking-[0.14em] ${user ? "text-white/70" : "text-[#0d96a7]"}`}>{speaker?.name ?? m.author}</div><p data-testid="case-message-content" className="whitespace-pre-wrap">{m.content || "Thinking…"}</p></div></div>;
}

export default function CaseConsole({ section }: { section: string }) {
  const { data: list } = useSectionCases(section);
  const [caseId, setCaseId] = useState<string | null>(null);
  useEffect(() => { if (!caseId && list?.length) setCaseId(list[0].id); }, [list, caseId]);
  const { data: info } = useQuery({ queryKey: ["case", caseId], queryFn: () => apiGet<CaseInfo>(`/cases/${caseId}`), enabled: Boolean(caseId) });
  const storageKey = caseId ? `nuvia-case-${caseId}` : "";
  const [session, setSession] = useState<CaseSession | null>(null);
  const [character, setCharacter] = useState("");
  const [draft, setDraft] = useState("");
  const [streaming, setStreaming] = useState(false);
  const [error, setError] = useState("");
  const [recommendation, setRecommendation] = useState("");
  const [report, setReport] = useState<AssessmentReport | null>(null);

  const { isSignedIn } = useAuth();
  useEffect(() => {
    setSession(null); setReport(null); setError(""); setCharacter("");
    if (!storageKey || !caseId || !isSignedIn) return;
    // Resume this browser's session (claimed on first signed-in open), else the latest one saved to the account on any device.
    const saved = localStorage.getItem(storageKey);
    const load = (id: string | null) => id ? apiGet<CaseSession>(`/case-sessions/${id}`).then((s) => { localStorage.setItem(storageKey, s.id); setSession(s); }) : Promise.resolve();
    load(saved).catch(() => { localStorage.removeItem(storageKey); return latestSession(caseId).then(load); }).then(() => saved ? undefined : latestSession(caseId).then(load)).catch(() => undefined);
  }, [storageKey, caseId, isSignedIn]);
  useEffect(() => { if (info && !character) setCharacter(info.characters[0]?.id ?? ""); }, [info, character]);

  const start = useMutation({ mutationFn: () => apiPost<CaseSession>(`/cases/${caseId}/sessions`, {}), onSuccess: (s) => { localStorage.setItem(storageKey, s.id); setSession(s); setReport(null); toast.success("Case started"); } });
  const assessM = useMutation({ mutationFn: () => apiPost<AssessmentReport>(`/case-sessions/${session?.id}/assessment`, { recommendation }), onSuccess: (r) => { setReport(r); toast.success("Learning report ready"); }, onError: () => toast.error("Assessment unavailable — please try again") });

  async function send() {
    if (!session || !draft.trim() || streaming) return;
    const content = draft.trim();
    setDraft(""); setError(""); setStreaming(true);
    const temp: MillerMessage = { id: `tmp-${Date.now()}`, role: "assistant", author: "Game Master", content: "", created_at: "" };
    setSession({ ...session, messages: [...session.messages, { id: `u-${Date.now()}`, role: "user", author: "You", content, created_at: "" }, temp] });
    try {
      await apiStreamPost<CaseStreamEvent>(`/case-sessions/${session.id}/messages`, { content, character }, (e) => {
        if (e.type === "delta") setSession((p) => p ? { ...p, messages: p.messages.map((m) => m.id === temp.id ? { ...m, content: m.content + e.content } : m) } : p);
        if (e.type === "complete" && e.session) setSession(e.session);
        if (e.type === "error") setError(e.content);
      });
    } catch { setError("The conversation could not be reached. Please try again."); }
    finally {
      setStreaming(false);
      const fresh = await apiGet<CaseSession>(`/case-sessions/${session.id}`).catch(() => null);
      if (fresh) setSession(fresh);
    }
  }

  function fresh() { localStorage.removeItem(storageKey); setSession(null); setReport(null); start.mutate(); }

  if (list && list.length === 0) return <div data-testid="case-console-unavailable" className="rounded-2xl border border-dashed border-[#e6b84a]/70 bg-[#fffaf0] p-8 text-center"><h4 className="font-heading text-xl font-semibold text-[#0b2846]">Live case not yet configured</h4><p className="mx-auto mt-2 max-w-lg text-sm leading-6 text-[#7a5d1c]">This lab’s introduction is ready. Its interactive case will be built from the official NUVIA master document once it is supplied, so no case facts or figures are invented.</p></div>;
  if (!list || !info) return <div data-testid="case-console-loading" className="h-96 animate-pulse rounded-2xl bg-[#eef4f6]" />;
  const who = info.characters.find((c) => c.id === character);

  return (
    <div data-testid="case-console" className="space-y-5">
      {list.length > 1 && <div data-testid="case-level-switcher" className="flex flex-wrap gap-2">{list.map((c) => <button key={c.id} type="button" data-testid={`case-level-${c.id}`} onClick={() => setCaseId(c.id)} className={`rounded-xl border px-4 py-2.5 text-left transition-colors duration-200 ${c.id === caseId ? "border-[#0b2846] bg-[#0b2846] text-white" : "border-[#d8e5eb] bg-white text-[#3f5b6d] hover:border-[#9fc6d0]"}`}><span className="block font-mono text-[10px] text-[#e6b84a]">LEVEL {c.level}</span><span className="text-sm font-bold">{c.level_name}</span></button>)}</div>}

      <div data-testid="case-brief" className="rounded-2xl border border-[#d8e5eb] bg-gradient-to-br from-[#0b2846] to-[#123e60] p-5 text-white sm:p-6">
        <div className="text-[10px] font-bold uppercase tracking-[0.18em] text-[#65e6e8]">Level {info.level} · {info.level_name}</div>
        <h3 data-testid="case-title" className="mt-2 font-heading text-2xl font-semibold">{info.title}</h3>
        <p data-testid="case-role" className="mt-1 text-sm text-[#e6b84a]">You are {info.student_role}</p>
        <p data-testid="case-intro" className="mt-3 max-w-3xl text-sm leading-6 text-white/75">{info.intro}</p>
      </div>

      <div className="grid gap-5 xl:grid-cols-[220px_minmax(0,1fr)_270px]">
        <aside data-testid="case-characters" className="rounded-2xl border border-[#d8e5eb] bg-white p-3">
          <div className="px-2 pb-2 text-[10px] font-bold uppercase tracking-[0.16em] text-[#668094]">Speak with</div>
          <div className="grid gap-1 sm:grid-cols-2 xl:grid-cols-1">{info.characters.map((c, i) => <button key={c.id} type="button" data-testid={`case-character-${c.id}`} onClick={() => setCharacter(c.id)} className={`flex items-center gap-3 rounded-xl p-2.5 text-left transition-colors duration-200 ${character === c.id ? "bg-[#dff7f8]" : "hover:bg-[#f5f9fa]"}`}>{c.image_url ? <img data-testid={`case-character-${c.id}-photo`} src={c.image_url} alt={c.name} loading="lazy" className={`h-10 w-10 shrink-0 rounded-full object-cover ring-2 ring-offset-1 transition-[box-shadow,transform] duration-200 ${character === c.id ? "scale-105 ring-[#15c5d5]" : "ring-transparent"}`} /> : <span className="grid h-10 w-10 shrink-0 place-items-center rounded-full text-xs font-bold text-white" style={{ background: AVATAR_COLORS[i % AVATAR_COLORS.length] }}>{initials(c.name)}</span>}<span className="min-w-0"><span className="block truncate text-sm font-bold text-[#0b2846]">{c.name}</span><span className="block truncate text-[10px] text-[#6b8291]">{c.role}</span></span></button>)}</div>
        </aside>

        <div data-testid="case-conversation" className="flex min-h-[560px] flex-col overflow-hidden rounded-2xl border border-[#d8e5eb] bg-[#eef5f7]">
          <div className="flex items-center justify-between gap-3 bg-[#0b2846] px-4 py-3 text-white"><div className="flex items-center gap-2 text-sm font-semibold"><MessageCircle size={16} className="text-[#65e6e8]" /> Live conversation</div>{session && <button type="button" data-testid="case-fresh-button" onClick={fresh} className="inline-flex items-center gap-1 rounded-full border border-white/20 px-3 py-1 text-[11px] font-semibold text-white/75 hover:bg-white/10"><RotateCcw size={12} /> Fresh start</button>}</div>
          {!session ? <div data-testid="case-start-state" className="flex flex-1 flex-col items-center justify-center p-8 text-center"><div className="grid h-14 w-14 place-items-center rounded-2xl bg-[#dff7f8] text-[#0d96a7]"><Sparkles size={24} /></div><h4 className="mt-4 font-heading text-xl font-semibold text-[#0b2846]">Begin Level {info.level}</h4><ul className="mt-3 max-w-lg space-y-2 text-left text-sm leading-6 text-[#5d7485]">{info.opening_facts.map((f) => <li key={f}>· {f}</li>)}</ul>{isSignedIn ? <Button data-testid="case-start-button" onClick={() => start.mutate()} disabled={start.isPending} className="mt-6 rounded-full bg-[#0b2846] px-6 text-white hover:bg-[#123e60]">{start.isPending ? "Opening…" : "Start the case"} <ArrowRight size={15} /></Button> : <Link to="/sign-in" data-testid="case-sign-in-to-start" className="mt-6 inline-flex items-center gap-2 rounded-full bg-[#0b2846] px-6 py-2.5 text-sm font-semibold text-white transition-colors duration-200 hover:bg-[#123e60]">Sign in to start the case <ArrowRight size={15} /></Link>}</div> : <>
            <div data-testid="case-message-list" className="flex-1 space-y-4 overflow-y-auto p-4 sm:p-6" style={{ maxHeight: 560 }}>{session.messages.map((m) => <Bubble key={m.id} m={m} chars={info.characters} />)}{streaming && <div data-testid="case-streaming" className="flex items-center gap-2 text-xs font-semibold text-[#0d96a7]"><span className="h-2 w-2 animate-pulse rounded-full bg-[#15c5d5]" /> Thinking…</div>}</div>
            <div className="border-t border-[#d5e3e8] bg-white p-3 sm:p-4"><div data-testid="case-speaking-with" className="mb-2 flex items-center gap-2 text-xs font-semibold text-[#668094]">{who?.image_url && <img src={who.image_url} alt="" className="h-6 w-6 rounded-full object-cover" />}Speaking with {who?.name ?? "the Game Master"}</div><div className="flex items-end gap-2"><Textarea data-testid="case-question-input" value={draft} onChange={(e) => setDraft(e.target.value)} onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); void send(); } }} placeholder="Ask a question, give advice or make a decision…" className="min-h-[56px] resize-none rounded-xl border-[#cbdde3]" /><Button data-testid="case-send-button" onClick={() => void send()} disabled={!draft.trim() || streaming} size="icon-lg" className="rounded-xl bg-[#15c5d5] text-[#08213a] hover:bg-[#65e6e8]"><Send size={17} /></Button></div>{error && <p data-testid="case-error" className="mt-2 text-xs font-semibold text-[#b44d44]">{error}</p>}</div>
          </>}
        </div>

        <aside className="space-y-4">
          <div data-testid="case-missions" className="rounded-2xl border border-[#d8e5eb] bg-white p-4"><div className="flex items-center justify-between"><span className="font-heading font-semibold text-[#0b2846]">Missions</span><span data-testid="case-missions-count" className="font-mono text-xs font-bold text-[#0d96a7]">{session?.discovered.length ?? 0}/{info.missions.length}</span></div><div className="mt-3 space-y-2.5">{info.missions.map((m) => { const on = session?.discovered.includes(m.key); return <div key={m.key} data-testid={`case-mission-${m.key}`} className="flex items-center gap-2.5 text-sm"><span className={`grid h-5 w-5 shrink-0 place-items-center rounded-full border ${on ? "border-[#15c5d5] bg-[#15c5d5] text-[#08213a]" : "border-[#cbdbe1] text-transparent"}`}>{on ? <Check size={12} /> : <Circle size={7} fill="currentColor" />}</span><span className={on ? "font-semibold text-[#31586b]" : "text-[#8396a2]"}>{m.label}</span></div>; })}</div></div>
          <div data-testid="case-notes" className="rounded-2xl border border-[#d8e5eb] bg-white p-4"><div className="flex items-center gap-2"><FileText size={16} className="text-[#e0a82d]" /><span className="font-heading font-semibold text-[#0b2846]">Discovered facts</span></div><div className="mt-3 max-h-[380px] space-y-3 overflow-y-auto">{session?.notes.length ? session.notes.map((n) => <details key={n.key} data-testid={`case-note-${n.key}`} open className="rounded-lg bg-[#f0f8f9] px-3 py-2"><summary className="cursor-pointer text-xs font-bold text-[#0d7480]">{n.label}</summary><ul className="mt-2 space-y-1.5 text-[11px] leading-5 text-[#46606f]">{n.facts.map((f) => <li key={f}>· {f}</li>)}</ul></details>) : <div data-testid="case-notes-empty" className="rounded-lg border border-dashed border-[#c9d9df] px-3 py-3 text-xs leading-5 text-[#8296a1]">Facts appear here only as your investigation reaches them.</div>}</div></div>
        </aside>
      </div>

      <div data-testid="case-recommendation" className="rounded-2xl border border-[#d8e5eb] bg-white p-5 sm:p-6"><div className="grid gap-5 lg:grid-cols-[0.7fr_1.3fr]"><div><div className="text-[10px] font-bold uppercase tracking-[0.18em] text-[#0d96a7]">Final step</div><h4 className="mt-2 font-heading text-2xl font-semibold text-[#0b2846]">Your recommendation</h4><p className="mt-2 text-sm leading-6 text-[#627986]">Summarise your decisions and reasoning. Different defensible answers are accepted — the report evaluates your reasoning.</p></div><div><Textarea data-testid="case-recommendation-input" value={recommendation} onChange={(e) => setRecommendation(e.target.value)} placeholder="Write your recommendation and explain why…" className="min-h-[130px] border-[#cbdde3]" /><div className="mt-3 flex flex-wrap items-center justify-between gap-2"><span className="text-xs text-[#8296a1]">{!session ? "Start the case first." : recommendation.trim().length < 30 ? "At least 30 characters." : "Ready to submit."}</span><Button data-testid="case-submit-recommendation" disabled={!session || recommendation.trim().length < 30 || assessM.isPending} onClick={() => assessM.mutate()} className="rounded-full bg-[#0b2846] px-5 text-white hover:bg-[#123e60]">{assessM.isPending ? "Reviewing…" : info.assessment_mode === "certificate" ? "Complete & get certificate" : info.assessment_mode === "debrief" ? "Submit for debrief" : "Submit for assessment"} <ArrowRight size={15} /></Button></div></div></div></div>

      {report && info.assessment_mode === "certificate" && <div data-testid="case-certificate" className="rounded-2xl border-2 border-[#e6b84a] bg-gradient-to-br from-[#08213a] to-[#123e60] p-6 text-white sm:p-8"><div className="text-center"><div className="text-[10px] font-bold uppercase tracking-[0.25em] text-[#e6b84a]">NUVIA Institute · Certificate of completion</div><h4 data-testid="case-certificate-title" className="mt-3 font-heading text-3xl font-semibold">{info.title}</h4><p className="mt-2 text-sm text-white/70">Unit 12 — conclusion and first-board-meeting checklist. No grading.</p></div><div className="mt-7 grid gap-6 md:grid-cols-3">{([["Units explored", report.strengths], ["The INED role", report.opportunities], ["First board meeting checklist", report.learning_points]] as const).map(([t, items]) => <div key={t}><h5 className="font-heading font-semibold text-[#65e6e8]">{t}</h5><ul data-testid={`case-certificate-${t.split(" ")[0].toLowerCase()}`} className="mt-2 space-y-1.5 text-sm leading-6 text-white/75">{items.map((x) => <li key={x}>· {x}</li>)}</ul></div>)}</div></div>}

      {report && info.assessment_mode !== "certificate" && <div data-testid="case-report" className="rounded-2xl bg-[#08213a] p-5 text-white sm:p-7"><div className="flex flex-wrap items-end justify-between gap-3"><div><div className="text-[10px] font-bold uppercase tracking-[0.18em] text-[#65e6e8]">Learning report</div><h4 className="mt-1 font-heading text-2xl font-semibold">Your decisions, reviewed</h4></div>{info.assessment_mode === "score" ? <div data-testid="case-report-total" className="rounded-xl border border-[#e6b84a]/40 bg-[#e6b84a]/10 px-4 py-2 font-mono text-3xl font-bold text-[#e6b84a]">{report.total}<span className="text-base text-white/45"> / 20</span></div> : <div data-testid="case-report-debrief-label" className="rounded-xl border border-[#65e6e8]/40 bg-[#65e6e8]/10 px-4 py-2 text-sm font-bold text-[#65e6e8]">Narrative debrief — no score</div>}</div><div className={`mt-6 grid gap-3 ${report.dimensions.length > 5 ? "md:grid-cols-3" : report.dimensions.length === 4 ? "md:grid-cols-4" : "md:grid-cols-5"}`}>{report.dimensions.map((d, i) => <div key={d.name} data-testid={`case-report-dimension-${i + 1}`} className="rounded-xl border border-white/10 bg-white/5 p-3"><div className="text-xs font-semibold leading-5 text-white/80">{d.name}</div>{info.assessment_mode === "score" && <div className="mt-2 font-mono text-xl font-bold text-[#65e6e8]">{d.score}<span className="text-xs text-white/40"> / 4</span></div>}<p className="mt-1 text-[11px] leading-5 text-white/55">{d.rationale}</p></div>)}</div><div className="mt-6 grid gap-5 md:grid-cols-3">{([["Strengths", report.strengths], ["Opportunities to improve", report.opportunities], ["Learning points", report.learning_points]] as const).map(([t, items]) => <div key={t}><h5 className="font-heading font-semibold">{t}</h5><ul data-testid={`case-report-${t.split(" ")[0].toLowerCase()}`} className="mt-2 space-y-1.5 text-sm leading-6 text-white/70">{items.map((x) => <li key={x}>· {x}</li>)}</ul></div>)}</div></div>}
    </div>
  );
}
