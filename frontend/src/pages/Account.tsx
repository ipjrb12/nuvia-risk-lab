import { Link, Navigate } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { Show } from "@clerk/react";
import { ArrowRight, BookOpen, CheckCircle2, ShieldCheck } from "lucide-react";
import BrandHeader from "@/components/BrandHeader";
import { apiGet } from "@/lib/api";
import { useMe, type HistoryItem } from "@/lib/account";

const fmt = (iso: string) => (iso ? new Date(iso).toLocaleString(undefined, { dateStyle: "medium", timeStyle: "short" }) : "");
const linkFor = (h: HistoryItem) => (h.kind === "miller" ? "/miller/discover" : h.section === "underwriter-practice" ? "/miller/practice" : h.section === "underwriter-decide" ? "/miller/decide" : `/sections/${h.section}#workspace`);

function AccountBody() {
  const { data: me } = useMe();
  const { data: history, isLoading } = useQuery({ queryKey: ["my-sessions"], queryFn: () => apiGet<HistoryItem[]>("/me/sessions") });
  return (
    <main className="mx-auto max-w-[1180px] px-5 py-12 sm:px-8">
      <div className="grid gap-5 lg:grid-cols-[0.8fr_1.2fr]">
        <section data-testid="account-profile-card" className="rounded-[1.4rem] bg-[#0b2846] p-7 text-white">
          <div className="text-xs font-bold uppercase tracking-[0.18em] text-[#65e6e8]">My account</div>
          <h1 data-testid="account-name" className="mt-3 font-heading text-3xl font-semibold">{me?.name || "…"}</h1>
          <p data-testid="account-email" className="mt-1 text-sm text-white/70">{me?.email}</p>
          <div className="mt-6 grid gap-2 text-sm">
            <div data-testid="account-email-status" className="flex items-center gap-2 text-white/80"><CheckCircle2 size={16} className="text-[#65e6e8]" />{me?.email_verified ? "Email verified" : "Email not verified"}</div>
            <div data-testid="account-role" className="flex items-center gap-2 text-white/80"><ShieldCheck size={16} className="text-[#e6b84a]" />Role: {me?.role}</div>
          </div>
          <div data-testid="account-access-card" className="mt-7 rounded-xl border border-white/15 bg-white/5 p-4 text-sm leading-6 text-white/75">Lab access status and purchase options will appear here once access management is switched on.</div>
          {me?.role === "admin" && <Link to="/admin/users" data-testid="account-admin-link" className="mt-5 inline-flex items-center gap-2 rounded-full bg-[#e6b84a] px-5 py-2.5 text-sm font-bold text-[#0b2846] transition-colors duration-200 hover:bg-[#f0c860]">Admin · Users <ArrowRight size={15} /></Link>}
        </section>
        <section data-testid="account-history" className="rounded-[1.4rem] border border-[#d8e5eb] bg-white p-7 shadow-[0_18px_60px_rgba(11,40,70,0.06)]">
          <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-[0.18em] text-[#0d96a7]"><BookOpen size={14} /> My labs</div>
          <h2 className="mt-2 font-heading text-2xl font-semibold text-[#0b2846]">Your learning history</h2>
          {isLoading && <div data-testid="account-history-loading" className="mt-6 h-24 animate-pulse rounded-xl bg-[#eef4f6]" />}
          {history && history.length === 0 && <p data-testid="account-history-empty" className="mt-6 text-sm text-[#627986]">No sessions yet. <Link to="/#modules" className="font-semibold text-[#0d96a7] underline">Explore the labs</Link> to start your first case.</p>}
          <ul className="mt-6 grid gap-3">
            {history?.map((h) => (
              <li key={h.id}>
                <Link to={linkFor(h)} data-testid={`account-history-item-${h.id}`} className="flex items-center justify-between gap-4 rounded-xl border border-[#e2edf0] bg-[#f8fbfc] p-4 transition-colors duration-200 hover:border-[#0d96a7]">
                  <div>
                    <div className="font-semibold text-[#0b2846]">{h.title}</div>
                    <div className="mt-1 text-xs text-[#6a8291]">{h.messages} messages · {h.discovered} topics discovered · {fmt(h.updated_at)}</div>
                  </div>
                  <span data-testid={`account-history-status-${h.id}`} className={`shrink-0 rounded-full px-3 py-1 text-[11px] font-bold uppercase tracking-[0.1em] ${h.status === "complete" ? "bg-[#dff7f8] text-[#0d8190]" : "bg-[#fff7df] text-[#9a6c0b]"}`}>{h.status === "complete" ? "Complete" : "In progress"}</span>
                </Link>
              </li>
            ))}
          </ul>
        </section>
      </div>
    </main>
  );
}

export default function Account() {
  return (
    <div data-testid="account-page" className="min-h-screen bg-[#f4f8fa]">
      <BrandHeader />
      <Show when="signed-in"><AccountBody /></Show>
      <Show when="signed-out"><Navigate to="/sign-in" replace /></Show>
    </div>
  );
}
