import { Navigate } from "react-router-dom";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { Show } from "@clerk/react";
import { toast } from "sonner";
import BrandHeader from "@/components/BrandHeader";
import { ApiError, apiGet, apiPatch } from "@/lib/api";
import { useMe, type UsersPage } from "@/lib/account";

function UsersBody() {
  const { data: me, isLoading: meLoading } = useMe();
  const qc = useQueryClient();
  const isAdmin = me?.role === "admin";
  const { data, isLoading } = useQuery({ queryKey: ["admin-users"], queryFn: () => apiGet<UsersPage>("/users"), enabled: isAdmin });
  const setRole = useMutation({
    mutationFn: ({ id, role }: { id: string; role: string }) => apiPatch(`/users/${id}/role`, { role }),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["admin-users"] }); toast.success("Role updated"); },
    onError: (e) => toast.error(e instanceof ApiError && e.status === 409 ? "Keep at least one admin" : "Could not change role"),
  });
  if (meLoading) return <div className="mx-auto mt-12 h-40 max-w-[1180px] animate-pulse rounded-xl bg-[#eef4f6]" />;
  if (!isAdmin) return <p data-testid="admin-forbidden" className="mx-auto max-w-[1180px] px-8 py-16 text-[#627986]">This area is for administrators only.</p>;
  return (
    <main className="mx-auto max-w-[1180px] px-5 py-12 sm:px-8">
      <div className="text-xs font-bold uppercase tracking-[0.18em] text-[#0d96a7]">Administration</div>
      <h1 className="mt-2 font-heading text-3xl font-semibold text-[#0b2846]">Registered users</h1>
      <p data-testid="admin-users-count" className="mt-1 text-sm text-[#627986]">{data?.users.length ?? 0} accounts</p>
      <div className="mt-6 overflow-x-auto rounded-2xl border border-[#d8e5eb] bg-white">
        <table data-testid="admin-users-table" className="w-full text-left text-sm">
          <thead className="bg-[#f4f8fa] text-[11px] font-bold uppercase tracking-[0.1em] text-[#6a8291]"><tr><th className="px-4 py-3">Name</th><th className="px-4 py-3">Email</th><th className="px-4 py-3">Verified</th><th className="px-4 py-3">Joined</th><th className="px-4 py-3">Role</th></tr></thead>
          <tbody>
            {isLoading && <tr><td colSpan={5} className="px-4 py-6 text-[#6a8291]">Loading…</td></tr>}
            {data?.users.map((u) => (
              <tr key={u.user_id} data-testid={`admin-user-row-${u.user_id}`} className="border-t border-[#eef3f5]">
                <td className="px-4 py-3 font-semibold text-[#0b2846]">{u.name}</td>
                <td className="px-4 py-3 text-[#4d6676]">{u.email}</td>
                <td className="px-4 py-3">{u.email_verified ? "Yes" : "No"}</td>
                <td className="px-4 py-3 text-[#6a8291]">{u.created_at ? new Date(u.created_at).toLocaleDateString() : ""}</td>
                <td className="px-4 py-3">
                  <select data-testid={`admin-user-role-select-${u.user_id}`} value={u.role} disabled={setRole.isPending} onChange={(e) => setRole.mutate({ id: u.user_id, role: e.target.value })} className="rounded-lg border border-[#d8e5eb] bg-white px-2 py-1.5">
                    {data.roles.map((r) => <option key={r} value={r}>{r}</option>)}
                  </select>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </main>
  );
}

export default function AdminUsers() {
  return (
    <div data-testid="admin-users-page" className="min-h-screen bg-[#f4f8fa]">
      <BrandHeader />
      <Show when="signed-in"><UsersBody /></Show>
      <Show when="signed-out"><Navigate to="/sign-in" replace /></Show>
    </div>
  );
}
