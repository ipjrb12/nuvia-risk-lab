import { useEffect, useState, type ReactNode } from "react";
import { useNavigate } from "react-router-dom";
import { toast } from "sonner";
import { Bar, BarChart, Cell, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import {
  BarChart3, Building2, Check, ChevronRight, CircleDollarSign, ClipboardCheck, FileImage, FileSearch, FileText, Gavel,
  Handshake, Landmark, Layers, ListChecks, Network, Plus, RotateCcw, Save, Scale, ShieldCheck, Target, Trash2, TrendingUp, Users, X,
} from "lucide-react";
import { Textarea } from "@/components/ui/textarea";
import { Input } from "@/components/ui/input";
import { Checkbox } from "@/components/ui/checkbox";
import { Button } from "@/components/ui/button";

/* ---------- shared helpers ---------- */

type Store = Record<string, unknown>;

function useWorkspace(slug: string) {
  const key = `nuvia-ws-${slug}`;
  const [data, setData] = useState<Store>(() => {
    try { return JSON.parse(localStorage.getItem(key) ?? "{}") as Store; } catch { return {}; }
  });
  useEffect(() => { localStorage.setItem(key, JSON.stringify(data)); }, [key, data]);
  function get<T>(field: string, fallback: T): T { return (data[field] as T | undefined) ?? fallback; }
  function set(field: string, value: unknown) { setData((prev) => ({ ...prev, [field]: value })); }
  function reset() { setData({}); localStorage.removeItem(key); toast.success("Workspace cleared"); }
  return { get, set, reset };
}

type WS = ReturnType<typeof useWorkspace>;

const NAVY = "#0b2846";
const TEAL = "#15c5d5";
const GOLD = "#e6b84a";

function Panel({ title, icon, children, id, aside }: { title: string; icon: ReactNode; children: ReactNode; id: string; aside?: ReactNode }) {
  return (
    <div data-testid={`ws-panel-${id}`} className="animate-in fade-in slide-in-from-bottom-1 duration-300">
      <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
        <div className="flex items-center gap-3"><span className="grid h-10 w-10 place-items-center rounded-xl bg-[#e3f7f8] text-[#0d8190]">{icon}</span><h3 data-testid={`ws-panel-${id}-title`} className="font-heading text-xl font-semibold text-[#0b2846]">{title}</h3></div>
        {aside}
      </div>
      {children}
    </div>
  );
}

function AwaitingNote({ id, text = "Awaiting official case material — no figures or facts have been supplied for this lab yet." }: { id: string; text?: string }) {
  return <div data-testid={`ws-awaiting-${id}`} className="mb-5 flex items-start gap-2 rounded-xl border border-dashed border-[#e6b84a]/70 bg-[#fffaf0] px-4 py-3 text-xs leading-5 text-[#7a5d1c]"><FileText size={14} className="mt-0.5 shrink-0" />{text}</div>;
}

function Notes({ ws, field, label, placeholder, rows = 4 }: { ws: WS; field: string; label: string; placeholder: string; rows?: number }) {
  return (
    <label className="block">
      <span data-testid={`ws-notes-${field}-label`} className="mb-1.5 block text-xs font-bold uppercase tracking-[0.12em] text-[#5d7485]">{label}</span>
      <Textarea data-testid={`ws-notes-${field}`} rows={rows} value={ws.get(field, "")} onChange={(e) => ws.set(field, e.target.value)} placeholder={placeholder} className="resize-y border-[#cbdde3] bg-white text-sm" />
    </label>
  );
}

function FieldGrid({ id, fields }: { id: string; fields: string[] }) {
  return (
    <div data-testid={`ws-fieldgrid-${id}`} className="grid gap-px overflow-hidden rounded-xl border border-[#dbe8ed] bg-[#dbe8ed] sm:grid-cols-2">
      {fields.map((f) => <div key={f} className="flex items-center justify-between gap-3 bg-white px-4 py-3"><span className="text-sm text-[#5d7485]">{f}</span><span data-testid={`ws-field-${id}-${slugify(f)}`} className="rounded-md bg-[#f1f5f7] px-2 py-0.5 text-xs font-semibold text-[#8aa0ad]">Not supplied</span></div>)}
    </div>
  );
}

function Checklist({ ws, field, items }: { ws: WS; field: string; items: string[] }) {
  const done = ws.get<string[]>(field, []);
  const pct = Math.round((done.length / items.length) * 100);
  return (
    <div>
      <div className="mb-3 flex items-center gap-3"><div className="h-2 flex-1 overflow-hidden rounded-full bg-[#e6eef1]"><div data-testid={`ws-checklist-${field}-bar`} className="h-full rounded-full bg-[#15c5d5] transition-[width] duration-500" style={{ width: `${pct}%` }} /></div><span data-testid={`ws-checklist-${field}-count`} className="font-mono text-xs font-bold text-[#0d8190]">{done.length}/{items.length}</span></div>
      <div className="grid gap-2">
        {items.map((item) => {
          const on = done.includes(item);
          return <label key={item} data-testid={`ws-check-${field}-${slugify(item)}`} className={`flex cursor-pointer items-center gap-3 rounded-xl border px-4 py-3 text-sm transition-colors duration-200 ${on ? "border-[#9fe3e8] bg-[#effbfb] text-[#0b5f69]" : "border-[#e1eaee] bg-white text-[#4a6577] hover:border-[#b9d3db]"}`}><Checkbox checked={on} onCheckedChange={(c) => ws.set(field, c ? [...done, item] : done.filter((d) => d !== item))} />{item}</label>;
        })}
      </div>
    </div>
  );
}

function Choice({ ws, field, options }: { ws: WS; field: string; options: { value: string; hint: string }[] }) {
  const value = ws.get(field, "");
  return (
    <div className="grid gap-2 sm:grid-cols-2">
      {options.map((o) => (
        <button key={o.value} type="button" data-testid={`ws-choice-${field}-${slugify(o.value)}`} onClick={() => ws.set(field, o.value)} className={`rounded-xl border p-4 text-left transition-[border-color,background-color,transform] duration-200 hover:-translate-y-0.5 ${value === o.value ? "border-[#15c5d5] bg-[#e9fafb] shadow-sm" : "border-[#e1eaee] bg-white hover:border-[#b9d3db]"}`}>
          <div className="flex items-center justify-between"><span className="text-sm font-bold text-[#0b2846]">{o.value}</span>{value === o.value && <Check size={16} className="text-[#0d96a7]" />}</div>
          <p className="mt-1 text-xs leading-5 text-[#6b8291]">{o.hint}</p>
        </button>
      ))}
    </div>
  );
}

function Rating({ ws, field, label }: { ws: WS; field: string; label: string }) {
  const v = ws.get<number>(field, 0);
  return (
    <div data-testid={`ws-rating-${field}`} className="rounded-xl border border-[#e1eaee] bg-white px-4 py-3">
      <div className="mb-2 flex items-center justify-between"><span className="text-sm font-semibold text-[#3f5b6d]">{label}</span><span data-testid={`ws-rating-${field}-value`} className="font-mono text-xs font-bold text-[#0d8190]">{v === 0 ? "Not rated" : `${v} / 5`}</span></div>
      <div className="flex gap-1.5">
        {[1, 2, 3, 4, 5].map((n) => <button key={n} type="button" aria-label={`${label} ${n}`} data-testid={`ws-rating-${field}-${n}`} onClick={() => ws.set(field, v === n ? 0 : n)} className={`h-2.5 flex-1 rounded-full transition-colors duration-200 ${n <= v ? (v >= 4 ? "bg-[#e6b84a]" : "bg-[#15c5d5]") : "bg-[#e6eef1] hover:bg-[#cfe3e8]"}`} />)}
      </div>
    </div>
  );
}

function ListBuilder({ ws, field, placeholder, tags }: { ws: WS; field: string; placeholder: string; tags?: string[] }) {
  const items = ws.get<{ text: string; tag: string }[]>(field, []);
  const [draft, setDraft] = useState("");
  const [tag, setTag] = useState(tags?.[0] ?? "");
  function add() { if (!draft.trim()) return; ws.set(field, [...items, { text: draft.trim(), tag }]); setDraft(""); }
  return (
    <div>
      <div className="flex flex-wrap gap-2">
        <Input data-testid={`ws-list-${field}-input`} value={draft} onChange={(e) => setDraft(e.target.value)} onKeyDown={(e) => { if (e.key === "Enter") add(); }} placeholder={placeholder} className="min-w-[200px] flex-1 border-[#cbdde3] bg-white" />
        {tags && <div className="flex gap-1 rounded-lg bg-[#eef4f6] p-1">{tags.map((t) => <button key={t} type="button" data-testid={`ws-list-${field}-tag-${slugify(t)}`} onClick={() => setTag(t)} className={`rounded-md px-2.5 py-1 text-xs font-semibold transition-colors duration-200 ${tag === t ? "bg-white text-[#0b2846] shadow-sm" : "text-[#6b8291]"}`}>{t}</button>)}</div>}
        <Button data-testid={`ws-list-${field}-add`} onClick={add} disabled={!draft.trim()} className="bg-[#0b2846] text-white hover:bg-[#123e60]"><Plus size={15} /> Add</Button>
      </div>
      <div data-testid={`ws-list-${field}-items`} className="mt-3 grid gap-2">
        {items.length === 0 && <div data-testid={`ws-list-${field}-empty`} className="rounded-xl border border-dashed border-[#c9d9df] px-4 py-4 text-center text-xs text-[#8296a1]">Nothing added yet.</div>}
        {items.map((it, i) => <div key={`${it.text}-${i}`} data-testid={`ws-list-${field}-item-${i}`} className="flex items-center gap-3 rounded-xl border border-[#e1eaee] bg-white px-4 py-2.5 text-sm text-[#3f5b6d]">{it.tag && <span className="rounded-md bg-[#fff4d9] px-2 py-0.5 text-[10px] font-bold uppercase text-[#8a6413]">{it.tag}</span>}<span className="flex-1">{it.text}</span><button type="button" aria-label="Remove" data-testid={`ws-list-${field}-remove-${i}`} onClick={() => ws.set(field, items.filter((_, j) => j !== i))} className="text-[#9ab0bb] transition-colors hover:text-[#b44d44]"><Trash2 size={15} /></button></div>)}
      </div>
    </div>
  );
}

function DecisionSubmit({ ws, choiceField, reasonField, label }: { ws: WS; choiceField: string; reasonField: string; label: string }) {
  const choice = ws.get(choiceField, "");
  const reason = ws.get(reasonField, "");
  const submitted = ws.get<string>(`${choiceField}-submitted`, "");
  return (
    <div className="mt-5">
      <Button data-testid="ws-submit-decision" disabled={!choice || reason.trim().length < 20} onClick={() => { ws.set(`${choiceField}-submitted`, new Date().toLocaleString()); toast.success(`${label} recorded`); }} className="rounded-full bg-[#0b2846] px-5 font-bold text-white hover:bg-[#123e60]"><Gavel size={15} /> Record {label.toLowerCase()}</Button>
      {(!choice || reason.trim().length < 20) && <p data-testid="ws-submit-hint" className="mt-2 text-xs text-[#8296a1]">Choose an option and write at least 20 characters of reasoning.</p>}
      {submitted && choice && <div data-testid="ws-decision-summary" className="mt-4 rounded-xl border border-[#9fe3e8] bg-[#effbfb] p-4 text-sm text-[#0b5f69]"><div className="flex items-center gap-2 font-bold"><ShieldCheck size={16} /> {label} recorded · {submitted}</div><p className="mt-1"><b>{choice}</b> — {reason}</p></div>}
    </div>
  );
}

function slugify(s: string) { return s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, ""); }

function TopBar({ title, ws, children }: { title: string; ws: WS; children?: ReactNode }) {
  const navigate = useNavigate();
  return (
    <div data-testid="ws-topbar" className="flex flex-wrap items-center justify-between gap-3 bg-[#0b2846] px-5 py-4 text-white sm:px-7">
      <div className="flex items-center gap-3">{children}<span data-testid="ws-topbar-title" className="font-heading font-semibold">{title}</span></div>
      <div className="flex gap-2">
        <button type="button" data-testid="ws-reset-button" onClick={ws.reset} className="inline-flex items-center gap-1.5 rounded-full border border-white/20 px-3 py-1.5 text-xs font-semibold text-white/75 transition-colors hover:bg-white/10"><RotateCcw size={13} /> Reset</button>
        <button type="button" data-testid="ws-save-exit-button" onClick={() => { toast.success("Progress saved on this browser"); navigate("/#modules"); }} className="inline-flex items-center gap-1.5 rounded-full bg-[#15c5d5] px-3.5 py-1.5 text-xs font-bold text-[#08213a] transition-colors hover:bg-[#65e6e8]"><Save size={13} /> Save & Exit</button>
      </div>
    </div>
  );
}

type Tab = { id: string; label: string; icon: ReactNode };

/* ---------- A. Claims: investigation-first ---------- */

const CLAIM_DOCS = [
  { id: "photos", label: "Damage photos", icon: <FileImage size={17} />, prompt: "What would you look for in the photos to confirm the cause and extent of damage?" },
  { id: "estimate", label: "Contractor estimate", icon: <FileText size={17} />, prompt: "How would you test whether the repair estimate is reasonable?" },
  { id: "weather", label: "Weather report", icon: <BarChart3 size={17} />, prompt: "How would independent weather data support or challenge the claim?" },
  { id: "incident", label: "Incident statement", icon: <FileSearch size={17} />, prompt: "What questions would you ask the family about what happened?" },
];

export function ClaimsWorkspace({ image }: { image: string }) {
  const ws = useWorkspace("family-claims");
  const tabs: Tab[] = [
    { id: "overview", label: "Claim overview", icon: <FileSearch size={16} /> },
    { id: "evidence", label: "Evidence & documents", icon: <FileImage size={16} /> },
    { id: "policy", label: "Policy & coverage", icon: <ShieldCheck size={16} /> },
    { id: "steps", label: "Investigation steps", icon: <ListChecks size={16} /> },
    { id: "decision", label: "Assess & settle", icon: <Scale size={16} /> },
  ];
  const [tab, setTab] = useState("overview");
  const [doc, setDoc] = useState(CLAIM_DOCS[0].id);
  const activeDoc = CLAIM_DOCS.find((d) => d.id === doc) ?? CLAIM_DOCS[0];
  const coverageQs = ["Is the cause of loss an insured peril?", "Do any exclusions apply?", "Which deductible applies?", "Are the policy limits sufficient?", "Were policy conditions met (notice, mitigation)?"];
  const answers = ws.get<Record<string, string>>("coverage", {});
  return (
    <div data-testid="ws-claims" className="overflow-hidden rounded-[1.8rem] border border-[#d8e5eb] bg-white shadow-[0_22px_70px_rgba(11,40,70,0.10)]">
      <TopBar title="Claims Management for a Family — Simulation" ws={ws}><ShieldCheck size={18} className="text-[#65e6e8]" /></TopBar>
      <div className="grid lg:grid-cols-[250px_1fr]">
        <aside data-testid="ws-nav" className="border-b border-[#d8e5eb] bg-[#f6fafb] p-4 lg:border-b-0 lg:border-r">
          <div className="relative">
            <div className="absolute bottom-4 left-[22px] top-4 w-px bg-[#cfe0e6]" />
            {tabs.map((t, i) => <button key={t.id} type="button" data-testid={`ws-tab-${t.id}`} onClick={() => setTab(t.id)} className={`relative mb-1 flex w-full items-center gap-3 rounded-xl px-3 py-3 text-left text-sm font-semibold transition-colors duration-200 ${tab === t.id ? "bg-[#d8f5f6] text-[#0b7280]" : "text-[#5d7485] hover:bg-white"}`}><span className={`relative z-10 grid h-6 w-6 place-items-center rounded-full text-[11px] font-bold ${tab === t.id ? "bg-[#15c5d5] text-[#08213a]" : "border border-[#cfe0e6] bg-white text-[#7f96a5]"}`}>{i + 1}</span>{t.label}</button>)}
          </div>
        </aside>
        <div className="min-h-[460px] p-5 sm:p-8">
          {tab === "overview" && <Panel id="overview" title="Claim file" icon={<FileSearch size={19} />}>
            <AwaitingNote id="overview" />
            <div className="grid gap-5 md:grid-cols-[1fr_1.1fr]">
              <img data-testid="ws-claim-image" src={image} alt="Illustrative storm-damaged house" className="h-56 w-full rounded-xl object-cover" />
              <div><div className="mb-2 text-xs font-bold uppercase tracking-[0.12em] text-[#5d7485]">Key details</div><FieldGrid id="claim" fields={["Date of loss", "Cause", "Claimed loss", "Status"]} /></div>
            </div>
            <div className="mt-5"><Notes ws={ws} field="first-notes" label="First observations" placeholder="What do you need to know first about this claim?" /></div>
          </Panel>}
          {tab === "evidence" && <Panel id="evidence" title="Evidence & documents" icon={<FileImage size={19} />}>
            <AwaitingNote id="evidence" text="No documents have been supplied yet. Plan what you would request and examine." />
            <div className="grid gap-4 md:grid-cols-[260px_1fr]">
              <div className="grid content-start gap-2">{CLAIM_DOCS.map((d) => <button key={d.id} type="button" data-testid={`ws-doc-${d.id}`} onClick={() => setDoc(d.id)} className={`flex items-center gap-3 rounded-xl border px-4 py-3 text-left text-sm font-semibold transition-colors duration-200 ${doc === d.id ? "border-[#15c5d5] bg-[#e9fafb] text-[#0b5f69]" : "border-[#e1eaee] bg-white text-[#4a6577] hover:border-[#b9d3db]"}`}>{d.icon}<span className="flex-1">{d.label}</span>{ws.get(`doc-${d.id}`, "") && <Check size={14} className="text-[#0d96a7]" />}<ChevronRight size={15} /></button>)}</div>
              <div data-testid="ws-doc-detail" className="rounded-xl border border-[#e1eaee] bg-[#fbfdfe] p-5"><div className="flex items-center gap-2 font-heading font-semibold text-[#0b2846]">{activeDoc.icon}{activeDoc.label}</div><div className="my-4 grid h-24 place-items-center rounded-lg border border-dashed border-[#c9d9df] text-xs text-[#8296a1]">No document supplied</div><Notes ws={ws} field={`doc-${activeDoc.id}`} label="Your review plan" placeholder={activeDoc.prompt} rows={3} /></div>
            </div>
          </Panel>}
          {tab === "policy" && <Panel id="policy" title="Policy & coverage" icon={<ShieldCheck size={19} />}>
            <AwaitingNote id="policy" text="No policy wording has been supplied. Record which coverage questions must be answered and your current view." />
            <div className="grid gap-2">{coverageQs.map((q) => <div key={q} data-testid={`ws-coverage-${slugify(q)}`} className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-[#e1eaee] bg-white px-4 py-3"><span className="text-sm text-[#3f5b6d]">{q}</span><div className="flex gap-1 rounded-lg bg-[#eef4f6] p-1">{["Yes", "No", "Unknown"].map((a) => <button key={a} type="button" data-testid={`ws-coverage-${slugify(q)}-${a.toLowerCase()}`} onClick={() => ws.set("coverage", { ...answers, [q]: a })} className={`rounded-md px-3 py-1 text-xs font-semibold transition-colors duration-200 ${answers[q] === a ? (a === "Yes" ? "bg-[#15c5d5] text-[#08213a]" : a === "No" ? "bg-[#0b2846] text-white" : "bg-[#e6b84a] text-[#08213a]") : "text-[#6b8291] hover:bg-white"}`}>{a}</button>)}</div></div>)}</div>
          </Panel>}
          {tab === "steps" && <Panel id="steps" title="Investigation steps" icon={<ListChecks size={19} />}>
            <Checklist ws={ws} field="steps" items={["Acknowledge the claim and explain next steps", "Confirm policy is in force and identify cover", "Inspect the damage or appoint a loss adjuster", "Collect and verify supporting documents", "Assess the cause of loss", "Quantify the loss and apply terms"]} />
          </Panel>}
          {tab === "decision" && <Panel id="decision" title="Loss assessment & settlement" icon={<Scale size={19} />}>
            <Choice ws={ws} field="decision" options={[{ value: "Accept in full", hint: "Covered loss, settle per policy terms." }, { value: "Accept in part", hint: "Some elements covered, others not." }, { value: "Decline", hint: "Loss falls outside the cover." }, { value: "Request more information", hint: "Evidence is not yet sufficient." }]} />
            <div className="mt-5"><Notes ws={ws} field="decision-reason" label="Reasoning" placeholder="Explain your decision and how you would communicate it to the family…" /></div>
            <DecisionSubmit ws={ws} choiceField="decision" reasonField="decision-reason" label="Settlement decision" />
          </Panel>}
        </div>
      </div>
    </div>
  );
}

/* ---------- B. Corporate: analytical ---------- */

const RISK_AREAS = ["Property damage", "Business interruption", "Liability", "Supply chain", "Cyber"];

export function CorporateWorkspace({ image }: { image: string }) {
  const ws = useWorkspace("corporate-underwriting");
  const tabs: Tab[] = [
    { id: "profile", label: "Company profile", icon: <Building2 size={15} /> },
    { id: "operations", label: "Operations", icon: <Layers size={15} /> },
    { id: "risk", label: "Risk assessment", icon: <Target size={15} /> },
    { id: "financials", label: "Financials", icon: <CircleDollarSign size={15} /> },
    { id: "exposure", label: "Exposure analysis", icon: <BarChart3 size={15} /> },
    { id: "terms", label: "Terms & decision", icon: <Gavel size={15} /> },
  ];
  const [tab, setTab] = useState("profile");
  const chart = RISK_AREAS.map((r) => ({ name: r, rating: ws.get<number>(`risk-${slugify(r)}`, 0) }));
  return (
    <div data-testid="ws-corporate" className="overflow-hidden rounded-[1.8rem] border border-[#d8e5eb] bg-white shadow-[0_22px_70px_rgba(11,40,70,0.10)]">
      <TopBar title="Corporate Underwriting — Simulation" ws={ws}><Building2 size={18} className="text-[#65e6e8]" /></TopBar>
      <div data-testid="ws-nav" className="flex gap-1 overflow-x-auto border-b border-[#d8e5eb] bg-[#f6fafb] px-3 py-2">
        {tabs.map((t) => <button key={t.id} type="button" data-testid={`ws-tab-${t.id}`} onClick={() => setTab(t.id)} className={`flex shrink-0 items-center gap-2 rounded-lg px-4 py-2.5 text-sm font-semibold transition-colors duration-200 ${tab === t.id ? "bg-[#0b2846] text-white" : "text-[#5d7485] hover:bg-white"}`}>{t.icon}{t.label}</button>)}
      </div>
      <div className="min-h-[460px] p-5 sm:p-8">
        {tab === "profile" && <Panel id="profile" title="Company overview" icon={<Building2 size={19} />}>
          <AwaitingNote id="profile" />
          <div className="grid gap-5 lg:grid-cols-[1fr_1.2fr]"><img data-testid="ws-company-image" src={image} alt="Illustrative corporate facility" className="h-56 w-full rounded-xl object-cover" /><FieldGrid id="company" fields={["Business", "Industry", "Annual revenue", "Locations", "Employees", "Loss history"]} /></div>
          <div className="mt-5"><Notes ws={ws} field="profile-questions" label="Questions for the client" placeholder="What would you ask before assessing this business?" /></div>
        </Panel>}
        {tab === "operations" && <Panel id="operations" title="Business operations" icon={<Layers size={19} />}>
          <div className="grid gap-5 lg:grid-cols-2"><Checklist ws={ws} field="ops" items={["Production processes", "Key sites and dependencies", "Fire protection and maintenance", "Key suppliers and customers", "IT systems and data", "Management and risk culture"]} /><Notes ws={ws} field="ops-notes" label="Operations notes" placeholder="Record what you would examine during a risk survey…" rows={10} /></div>
        </Panel>}
        {tab === "risk" && <Panel id="risk" title="Key risk areas — your assessment" icon={<Target size={19} />}>
          <p className="mb-4 text-sm text-[#6b8291]">Rate each area based on your own judgement (1 = low, 5 = severe). These are your ratings, not case data.</p>
          <div className="grid gap-3 md:grid-cols-2">{RISK_AREAS.map((r) => <Rating key={r} ws={ws} field={`risk-${slugify(r)}`} label={r} />)}</div>
        </Panel>}
        {tab === "financials" && <Panel id="financials" title="Financial information" icon={<CircleDollarSign size={19} />}>
          <AwaitingNote id="financials" text="No financial statements have been supplied. Decide which metrics you would need." />
          <Checklist ws={ws} field="fin" items={["Revenue and gross profit", "Values at risk by site", "Business interruption values", "Balance sheet strength", "Claims and loss history"]} />
          <div className="mt-5"><Notes ws={ws} field="fin-notes" label="Why these metrics matter" placeholder="Explain how each metric would influence your underwriting view…" /></div>
        </Panel>}
        {tab === "exposure" && <Panel id="exposure" title="Exposure analysis" icon={<BarChart3 size={19} />}>
          <p className="mb-4 text-sm text-[#6b8291]">Built from your risk ratings. Update them in Risk assessment.</p>
          <div data-testid="ws-exposure-chart" className="h-72 rounded-xl border border-[#e1eaee] bg-[#fbfdfe] p-4">
            <ResponsiveContainer width="100%" height="100%"><BarChart data={chart} layout="vertical" margin={{ left: 40 }}><XAxis type="number" domain={[0, 5]} ticks={[0, 1, 2, 3, 4, 5]} /><YAxis type="category" dataKey="name" width={140} tick={{ fontSize: 12 }} /><Tooltip /><Bar dataKey="rating" radius={[0, 6, 6, 0]}>{chart.map((c) => <Cell key={c.name} fill={c.rating >= 4 ? GOLD : TEAL} />)}</Bar></BarChart></ResponsiveContainer>
          </div>
          <div className="mt-5"><Notes ws={ws} field="exposure-notes" label="Exposure commentary" placeholder="Which exposures drive your decision, and why?" rows={3} /></div>
        </Panel>}
        {tab === "terms" && <Panel id="terms" title="Underwriting terms & decision" icon={<Gavel size={19} />}>
          <Choice ws={ws} field="decision" options={[{ value: "Accept", hint: "Standard terms are appropriate." }, { value: "Accept with conditions", hint: "Require improvements or special terms." }, { value: "Refer", hint: "Needs senior or specialist review." }, { value: "Decline", hint: "Risk is outside appetite." }]} />
          <div className="mt-5 grid gap-4 md:grid-cols-2"><Notes ws={ws} field="conditions" label="Conditions & risk improvements" placeholder="e.g. what must the client do before cover starts?" rows={3} /><Notes ws={ws} field="decision-reason" label="Reasoning" placeholder="Justify your underwriting decision…" rows={3} /></div>
          <DecisionSubmit ws={ws} choiceField="decision" reasonField="decision-reason" label="Underwriting decision" />
        </Panel>}
      </div>
    </div>
  );
}

/* ---------- C. Captive: strategy-first ---------- */

const MIX = [{ key: "retention", label: "Retention", color: NAVY }, { key: "captive", label: "Captive", color: TEAL }, { key: "insurance", label: "Insurance", color: "#8fe3ea" }, { key: "reinsurance", label: "Reinsurance", color: GOLD }];
const STRUCTURES = [
  { value: "Single-parent captive", hint: "Owned by one organisation to insure its own risks." },
  { value: "Group captive", hint: "Shared by several organisations with similar risks." },
  { value: "Protected cell", hint: "Ring-fenced cells within a shared captive." },
  { value: "Rent-a-captive", hint: "Use another party's captive without owning one." },
];

export function CaptiveWorkspace() {
  const ws = useWorkspace("captive-management");
  const tabs: Tab[] = [
    { id: "profile", label: "Risk profile", icon: <Target size={18} /> },
    { id: "mix", label: "Retention & transfer", icon: <Layers size={18} /> },
    { id: "structure", label: "Captive structure", icon: <Network size={18} /> },
    { id: "capital", label: "Capital & financing", icon: <Landmark size={18} /> },
    { id: "scenario", label: "Scenarios", icon: <TrendingUp size={18} /> },
    { id: "recommend", label: "Recommendation", icon: <Gavel size={18} /> },
  ];
  const [tab, setTab] = useState("profile");
  const mix = MIX.map((m) => ({ ...m, value: ws.get<number>(`mix-${m.key}`, 25) }));
  const total = mix.reduce((a, b) => a + b.value, 0) || 1;
  let acc = 0;
  const mixStops = mix.map((m) => { const from = (acc / total) * 100; acc += m.value; return `${m.color} ${from}% ${(acc / total) * 100}%`; }).join(", ");
  const severity = ws.get<number>("severity", 50);
  const retainedShare = (mix[0].value + mix[1].value) / total;
  const scenario = [{ name: "Retained (you + captive)", value: Math.round(severity * retainedShare) }, { name: "Transferred to market", value: Math.round(severity * (1 - retainedShare)) }];
  return (
    <div data-testid="ws-captive" className="overflow-hidden rounded-[1.8rem] border border-[#d8e5eb] bg-white shadow-[0_22px_70px_rgba(11,40,70,0.10)]">
      <TopBar title="Captive Management — Simulation" ws={ws}><Network size={18} className="text-[#65e6e8]" /></TopBar>
      <div data-testid="ws-nav" className="relative bg-[radial-gradient(circle_at_center,#e9f8f9,#f6fafb_70%)] px-4 py-6">
        <div className="mx-auto grid max-w-4xl grid-cols-3 gap-3 sm:grid-cols-6">
          {tabs.map((t, i) => <button key={t.id} type="button" data-testid={`ws-tab-${t.id}`} onClick={() => setTab(t.id)} className="group flex flex-col items-center gap-2 text-center"><span className={`grid h-14 w-14 place-items-center rounded-full border-2 transition-[background-color,border-color,transform] duration-200 group-hover:scale-105 ${tab === t.id ? "border-[#e6b84a] bg-[#0b2846] text-[#65e6e8]" : "border-[#cfe0e6] bg-white text-[#0d8190]"}`}>{t.icon}</span><span className={`text-[11px] font-bold leading-tight ${tab === t.id ? "text-[#0b2846]" : "text-[#6b8291]"}`}><span className="block font-mono text-[10px] text-[#e0a82d]">0{i + 1}</span>{t.label}</span></button>)}
        </div>
      </div>
      <div className="min-h-[440px] border-t border-[#d8e5eb] p-5 sm:p-8">
        {tab === "profile" && <Panel id="profile" title="Risk profile" icon={<Target size={19} />}>
          <AwaitingNote id="profile" />
          <ListBuilder ws={ws} field="risks" placeholder="Add a risk the organisation faces…" tags={["Frequency", "Severity", "Emerging"]} />
        </Panel>}
        {tab === "mix" && <Panel id="mix" title="Risk financing mix — your proposal" icon={<Layers size={19} />}>
          <div className="grid items-center gap-6 lg:grid-cols-[280px_1fr]">
            <div data-testid="ws-mix-chart" className="relative mx-auto h-60 w-60 rounded-full transition-[background] duration-300" style={{ background: `conic-gradient(${mixStops})` }}><div className="absolute inset-[22%] grid place-items-center rounded-full bg-white text-center shadow-inner"><div><div className="text-[10px] font-bold uppercase tracking-wider text-[#6b8291]">Your mix</div><div className="font-heading text-2xl font-semibold text-[#0b2846]">100%</div></div></div></div>
            <div className="grid gap-3">{mix.map((m) => <label key={m.key} data-testid={`ws-mix-${m.key}`} className="rounded-xl border border-[#e1eaee] bg-white px-4 py-3"><div className="mb-1 flex items-center justify-between text-sm"><span className="flex items-center gap-2 font-semibold text-[#3f5b6d]"><span className="h-3 w-3 rounded-sm" style={{ background: m.color }} />{m.label}</span><span data-testid={`ws-mix-${m.key}-value`} className="font-mono text-xs font-bold text-[#0d8190]">{Math.round((m.value / total) * 100)}%</span></div><input type="range" min={0} max={100} value={m.value} data-testid={`ws-mix-${m.key}-slider`} onChange={(e) => ws.set(`mix-${m.key}`, Number(e.target.value))} className="w-full accent-[#15c5d5]" /></label>)}</div>
          </div>
          <div className="mt-5"><Notes ws={ws} field="mix-notes" label="Why this mix?" placeholder="Explain which risks you retain and which you transfer…" rows={3} /></div>
        </Panel>}
        {tab === "structure" && <Panel id="structure" title="Captive structure" icon={<Network size={19} />}>
          <Choice ws={ws} field="structure" options={STRUCTURES} />
          <div className="mt-5"><Notes ws={ws} field="domicile" label="Domicile & regulatory considerations" placeholder="What would you consider when choosing where to establish the captive?" rows={3} /></div>
        </Panel>}
        {tab === "capital" && <Panel id="capital" title="Capital & financing" icon={<Landmark size={19} />}>
          <AwaitingNote id="capital" text="No capital, cost or loss figures have been supplied. Record your approach and the data you would need." />
          <div className="grid gap-4 md:grid-cols-2"><Notes ws={ws} field="capital" label="Capitalisation approach" placeholder="How would you size and fund the captive's capital?" /><Notes ws={ws} field="financing" label="Financing & cost considerations" placeholder="Premiums, fronting, reinsurance cost, investment income…" /></div>
          <div className="mt-4"><Checklist ws={ws} field="governance" items={["Board and governance structure", "Regulatory capital requirements", "Fronting insurer arrangements", "Tax and transfer pricing review"]} /></div>
        </Panel>}
        {tab === "scenario" && <Panel id="scenario" title="Scenario analysis" icon={<TrendingUp size={19} />}>
          <p className="mb-4 text-sm text-[#6b8291]">Illustrative only: shows how a loss of your chosen severity would be split under <b>your</b> financing mix. No monetary values are assumed.</p>
          <label data-testid="ws-severity" className="mb-4 block rounded-xl border border-[#e1eaee] bg-white px-4 py-3"><div className="mb-1 flex justify-between text-sm font-semibold text-[#3f5b6d]"><span>Loss severity (relative index)</span><span data-testid="ws-severity-value" className="font-mono text-xs text-[#0d8190]">{severity}</span></div><input type="range" min={0} max={100} value={severity} data-testid="ws-severity-slider" onChange={(e) => ws.set("severity", Number(e.target.value))} className="w-full accent-[#e6b84a]" /></label>
          <div data-testid="ws-scenario-chart" className="h-56 rounded-xl border border-[#e1eaee] bg-[#fbfdfe] p-4"><ResponsiveContainer width="100%" height="100%"><BarChart data={scenario}><XAxis dataKey="name" tick={{ fontSize: 12 }} /><YAxis domain={[0, 100]} /><Tooltip /><Bar dataKey="value" radius={[6, 6, 0, 0]}><Cell fill={NAVY} /><Cell fill={GOLD} /></Bar></BarChart></ResponsiveContainer></div>
          <div className="mt-5"><Notes ws={ws} field="scenario-notes" label="What does this tell you?" placeholder="Is the retained share tolerable? What would you change?" rows={3} /></div>
        </Panel>}
        {tab === "recommend" && <Panel id="recommend" title="Strategic recommendation" icon={<Gavel size={19} />}>
          <Choice ws={ws} field="decision" options={[{ value: "Proceed", hint: "Establish the captive as designed." }, { value: "Proceed with conditions", hint: "Proceed after specific changes." }, { value: "Further study", hint: "More data is needed first." }, { value: "Do not proceed", hint: "Conventional insurance is preferable." }]} />
          <div className="mt-5"><Notes ws={ws} field="decision-reason" label="Recommendation to the Board" placeholder="Summarise your recommendation and the trade-offs…" /></div>
          <DecisionSubmit ws={ws} choiceField="decision" reasonField="decision-reason" label="Recommendation" />
        </Panel>}
      </div>
    </div>
  );
}

/* ---------- D. Broking: market comparison ---------- */

type Quote = { insurer: string; coverage: string; deductible: string; premium: string };
const EMPTY_QUOTES: Quote[] = [0, 1, 2].map(() => ({ insurer: "", coverage: "", deductible: "", premium: "" }));

export function BrokingWorkspace() {
  const ws = useWorkspace("broking");
  const tabs: Tab[] = [
    { id: "brief", label: "Client brief", icon: <Users size={16} /> },
    { id: "requirements", label: "Requirements", icon: <ClipboardCheck size={16} /> },
    { id: "market", label: "Market quotations", icon: <BarChart3 size={16} /> },
    { id: "compare", label: "Coverage comparison", icon: <Scale size={16} /> },
    { id: "negotiation", label: "Negotiation", icon: <Handshake size={16} /> },
    { id: "placement", label: "Placement", icon: <Gavel size={16} /> },
  ];
  const [tab, setTab] = useState("brief");
  const quotes = ws.get<Quote[]>("quotes", EMPTY_QUOTES);
  const named = quotes.filter((q) => q.insurer.trim());
  const fav = ws.get("favourite", "");
  function setQuote(i: number, k: keyof Quote, v: string) { ws.set("quotes", quotes.map((q, j) => (j === i ? { ...q, [k]: v } : q))); }
  return (
    <div data-testid="ws-broking" className="overflow-hidden rounded-[1.8rem] border border-[#d8e5eb] bg-white shadow-[0_22px_70px_rgba(11,40,70,0.10)]">
      <TopBar title="Broking — Simulation" ws={ws}><Handshake size={18} className="text-[#65e6e8]" /></TopBar>
      <div className="grid lg:grid-cols-[1fr_250px]">
        <div className="order-2 min-h-[460px] p-5 sm:p-8 lg:order-1">
          {tab === "brief" && <Panel id="brief" title="Client brief" icon={<Users size={19} />}>
            <AwaitingNote id="brief" text="No client case has been supplied. Draft the brief you would prepare after meeting a client." />
            <div className="grid gap-4 md:grid-cols-2"><Notes ws={ws} field="client" label="Client & business" placeholder="Who is the client, and what do they do?" rows={3} /><Notes ws={ws} field="concerns" label="Key concerns" placeholder="What is the client most worried about?" rows={3} /><Notes ws={ws} field="appetite" label="Risk appetite & budget approach" placeholder="How much risk is the client willing to retain?" rows={3} /><Notes ws={ws} field="current" label="Current insurance arrangements" placeholder="What would you ask about their existing cover?" rows={3} /></div>
          </Panel>}
          {tab === "requirements" && <Panel id="requirements" title="Client requirements" icon={<ClipboardCheck size={19} />}>
            <ListBuilder ws={ws} field="reqs" placeholder="Add a requirement (e.g. cover for business interruption)…" tags={["Must", "Should", "Nice"]} />
          </Panel>}
          {tab === "market" && <Panel id="market" title="Market quotations" icon={<BarChart3 size={19} />}>
            <AwaitingNote id="market" text="No quotations have been supplied. Enter the terms you obtain from insurers to compare them." />
            <div className="overflow-x-auto rounded-xl border border-[#e1eaee]"><table data-testid="ws-quotes-table" className="w-full min-w-[640px] text-sm"><thead className="bg-[#f6fafb] text-left text-xs uppercase tracking-wider text-[#5d7485]"><tr><th className="px-3 py-2.5">Insurer</th><th className="px-3 py-2.5">Coverage (key terms)</th><th className="px-3 py-2.5">Deductible</th><th className="px-3 py-2.5">Annual premium</th></tr></thead><tbody>{quotes.map((q, i) => <tr key={i} className="border-t border-[#e1eaee]">{(["insurer", "coverage", "deductible", "premium"] as (keyof Quote)[]).map((k) => <td key={k} className="p-2"><Input data-testid={`ws-quote-${i}-${k}`} value={q[k]} onChange={(e) => setQuote(i, k, e.target.value)} placeholder={k === "insurer" ? `Insurer ${String.fromCharCode(65 + i)}` : "Awaiting quotation"} className="border-[#dbe8ed] bg-white" /></td>)}</tr>)}</tbody></table></div>
          </Panel>}
          {tab === "compare" && <Panel id="compare" title="Coverage & deductible comparison" icon={<Scale size={19} />}>
            {named.length === 0 ? <div data-testid="ws-compare-empty" className="rounded-xl border border-dashed border-[#c9d9df] p-8 text-center text-sm text-[#8296a1]">Enter at least one insurer in Market quotations to compare.<div className="mt-3"><Button data-testid="ws-compare-go-market" variant="outline" onClick={() => setTab("market")}>Go to Market quotations</Button></div></div> :
              <div className="grid gap-3 md:grid-cols-3">{named.map((q) => <button key={q.insurer} type="button" data-testid={`ws-compare-card-${slugify(q.insurer)}`} onClick={() => ws.set("favourite", q.insurer)} className={`rounded-xl border p-4 text-left transition-[border-color,transform] duration-200 hover:-translate-y-0.5 ${fav === q.insurer ? "border-[#15c5d5] bg-[#e9fafb]" : "border-[#e1eaee] bg-white"}`}><div className="flex items-center justify-between font-heading font-semibold text-[#0b2846]">{q.insurer}{fav === q.insurer && <span className="rounded-full bg-[#15c5d5] px-2 py-0.5 text-[10px] font-bold text-[#08213a]">BEST FIT</span>}</div><dl className="mt-3 space-y-2 text-xs"><div><dt className="text-[#8296a1]">Coverage</dt><dd className="font-semibold text-[#3f5b6d]">{q.coverage || "—"}</dd></div><div><dt className="text-[#8296a1]">Deductible</dt><dd className="font-semibold text-[#3f5b6d]">{q.deductible || "—"}</dd></div><div><dt className="text-[#8296a1]">Premium</dt><dd className="font-semibold text-[#3f5b6d]">{q.premium || "—"}</dd></div></dl></button>)}</div>}
            <div className="mt-5"><Notes ws={ws} field="compare-notes" label="Comparison notes" placeholder="Which differences in coverage and deductibles matter most to this client?" rows={3} /></div>
          </Panel>}
          {tab === "negotiation" && <Panel id="negotiation" title="Negotiation focus" icon={<Handshake size={19} />}>
            <Checklist ws={ws} field="negotiation" items={["Coverage enhancements", "Deductible options", "Premium and payment terms", "Additional conditions or exclusions"]} />
            <div className="mt-5"><Notes ws={ws} field="negotiation-notes" label="Negotiation plan" placeholder="What will you ask each insurer for, and what can you concede?" /></div>
          </Panel>}
          {tab === "placement" && <Panel id="placement" title="Final placement recommendation" icon={<Gavel size={19} />}>
            {named.length === 0 ? <AwaitingNote id="placement" text="Add insurers in Market quotations to choose a placement." /> : <Choice ws={ws} field="decision" options={named.map((q) => ({ value: q.insurer, hint: q.coverage || "Coverage terms not entered" }))} />}
            <div className="mt-5"><Notes ws={ws} field="decision-reason" label="Recommendation to the client" placeholder="Explain why this placement best meets the client's needs…" /></div>
            <DecisionSubmit ws={ws} choiceField="decision" reasonField="decision-reason" label="Placement recommendation" />
          </Panel>}
        </div>
        <aside data-testid="ws-nav" className="order-1 border-b border-[#d8e5eb] bg-[#f6fafb] p-4 lg:order-2 lg:border-b-0 lg:border-l">
          <div className="mb-3 px-2 text-[10px] font-bold uppercase tracking-[0.18em] text-[#668094]">Placement workflow</div>
          {tabs.map((t) => <button key={t.id} type="button" data-testid={`ws-tab-${t.id}`} onClick={() => setTab(t.id)} className={`mb-1 flex w-full items-center gap-3 rounded-xl px-3 py-3 text-left text-sm font-semibold transition-colors duration-200 ${tab === t.id ? "bg-[#0b2846] text-white" : "text-[#5d7485] hover:bg-white"}`}>{t.icon}{t.label}</button>)}
          {fav && <div data-testid="ws-favourite" className="mt-4 rounded-xl border border-[#9fe3e8] bg-white p-3 text-xs text-[#0b5f69]"><b>Best fit so far:</b> {fav}<button type="button" aria-label="Clear" data-testid="ws-favourite-clear" onClick={() => ws.set("favourite", "")} className="float-right text-[#9ab0bb] hover:text-[#b44d44]"><X size={13} /></button></div>}
        </aside>
      </div>
    </div>
  );
}
