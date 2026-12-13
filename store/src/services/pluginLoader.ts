import type { StoreIndex } from "../types/plugin";
import { resolveIndexUrl } from "./dataSource";

async function fetchJson<T>(url: string): Promise<T> {
  const res = await fetch(url, { headers: { Accept: "application/json" } });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status}: ${url}`);
  }
  return (await res.json()) as T;
}

export async function loadIndex(): Promise<StoreIndex> {
  return fetchJson<StoreIndex>(resolveIndexUrl());
}
