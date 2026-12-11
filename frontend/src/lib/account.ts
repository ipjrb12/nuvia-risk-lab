import { useQuery } from "@tanstack/react-query";
import { useAuth } from "@clerk/react";
import { apiGet } from "@/lib/api";

// Mirrors backend/models/account.py — keep in sync.
export interface Me { user_id: string; name: string; email: string; role: string; status: string; email_verified: boolean; created_at: string }
export interface HistoryItem { id: string; kind: "case" | "miller"; case_id: string; section: string; title: string; status: string; discovered: number; messages: number; updated_at: string }
export interface UserRow { user_id: string; name: string; email: string; role: string; status: string; email_verified: boolean; created_at: string }
export interface UsersPage { roles: string[]; users: UserRow[] }

export function useMe() {
  const { isSignedIn, isLoaded } = useAuth();
  const q = useQuery({ queryKey: ["me"], queryFn: () => apiGet<Me>("/me"), enabled: Boolean(isLoaded && isSignedIn), staleTime: 60_000 });
  return { ...q, isSignedIn: Boolean(isSignedIn), isLoaded };
}

export const latestSession = (caseId: string) => apiGet<HistoryItem[]>(`/me/sessions?case_id=${encodeURIComponent(caseId)}`).then((items) => items[0]?.id ?? null);
