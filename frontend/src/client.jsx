import { useState, useEffect } from "react";
export const stages = [
  "Saved",
  "Applied",
  "Screening",
  "Interview",
  "Offer",
  "Rejected",
  "Ghosted",
];
export async function api(path, body, method = body ? "POST" : "GET") {
  const res = await fetch("/api" + path, {
    method,
    headers: { "Content-Type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!res.ok)
    throw Error(
      {
        401: "Sign in again or check your password.",
        409: "This action is unavailable. Refresh the page or check the Demo limit.",
        429: "Too many requests. Please wait a minute.",
      }[res.status] || (await res.json()).error.message,
    );
  return res.json();
}
export function useLoad(path) {
  const [version, reload] = useState(0);
  const [value, set] = useState({});
  useEffect(() => {
    let active = true;
    set({});
    api(path)
      .then((data) => {
        if (active) set({ data });
      })
      .catch((e) => {
        if (active) set({ error: e.message });
      });
    return () => {
      active = false;
    };
  }, [path, version]);
  return { ...value, refresh: () => reload((x) => x + 1) };
}
export function Copy({ text }) {
  const [label, set] = useState("Copy message");
  return (
    <button
      type="button"
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(text);
          set("Copied");
        } catch {
          set("Select and copy manually");
        }
      }}
    >
      {label}
    </button>
  );
}
export function State({ error, refresh }) {
  return error ? (
    <div role="alert">
      {error} <button onClick={refresh}>Try again</button>
    </div>
  ) : (
    <p role="status">Loading…</p>
  );
}
