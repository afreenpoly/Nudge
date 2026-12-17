import { test, expect, afterEach, vi } from "vitest";
import { render, screen, cleanup, fireEvent } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import App, { Today, Board } from "../src/App";
afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});
function response(data) {
  vi.stubGlobal(
    "fetch",
    vi.fn(async () => ({ ok: true, json: async () => data })),
  );
}
test("entry", async () => {
  response({ workspace: null });
  render(<App />);
  expect(await screen.findByText("Nudge")).toBeTruthy();
});
test("quiet day", async () => {
  response({
    today: [],
    overdue: [],
    upcoming: [],
    stale: [],
    date: "2026-12-18",
  });
  render(
    <MemoryRouter>
      <Today />
    </MemoryRouter>,
  );
  expect(await screen.findByText(/caught up/)).toBeTruthy();
});
test("move button", async () => {
  response([{ id: 1, company: "Test", role: "Engineer", status: "Saved" }]);
  render(
    <MemoryRouter>
      <Board />
    </MemoryRouter>,
  );
  fireEvent.change(await screen.findByLabelText("Stage for Test"), {
    target: { value: "Applied" },
  });
  fireEvent.click(screen.getByText("Move"));
  expect(fetch).toHaveBeenCalledWith(
    "/api/applications/1/move",
    expect.objectContaining({ method: "POST" }),
  );
});
