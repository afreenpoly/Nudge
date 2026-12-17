import { useState } from "react";
import { BrowserRouter, Routes, Route, Link, NavLink } from "react-router-dom";
import { api, Copy, State, stages, useLoad } from "./client";
import "./style.css";

function Brand() {
  return (
    <div className="brand">
      <span aria-hidden="true">↗</span>Nudge
    </div>
  );
}
function Entry({ update }) {
  const [error, set] = useState("");
  async function enter(path, body) {
    try {
      set("");
      update((await api(path, body)).workspace);
    } catch (e) {
      set(e.message);
    }
  }
  return (
    <main className="entry">
      <section>
        <Brand />
        <h1>
          Know when to
          <br />
          follow up<span>.</span>
        </h1>
        <p>
          See which applications need attention today and which ones can wait.
        </p>
        <button className="primary" onClick={() => enter("/demo", {})}>
          Explore Demo →
        </button>
        <p className="hint">Shared workspace · Use sample data only</p>
      </section>
      <form
        className="panel"
        onSubmit={(e) => {
          e.preventDefault();
          enter("/login", { password: e.target.password.value });
        }}
      >
        <h2>Owner sign in</h2>
        <label>
          Password
          <input
            name="password"
            type="password"
            required
            autoComplete="current-password"
          />
        </label>
        <button className="dark">Sign in</button>
        {error && <p role="alert">{error}</p>}
      </form>
    </main>
  );
}
const names = {
  nudge: "Follow up",
  second_nudge: "Second follow-up",
  ghost_check: "Review silence",
  thank_you: "Send thanks",
  check_in: "Check in",
  offer_deadline: "Review offer",
};
function Tile({ app }) {
  return (
    <Link
      className="tile"
      to={"/application/" + (app.application_id || app.id)}
    >
      <span className="avatar">{app.company.slice(0, 2).toUpperCase()}</span>
      <span>
        <strong>{app.company}</strong>
        <small>{app.role}</small>
      </span>
    </Link>
  );
}
function Task({ task, refresh }) {
  const [error, set] = useState("");
  async function act(action) {
    try {
      await api("/followups/" + task.id + "/" + action, { days: 1 });
      refresh();
    } catch (e) {
      set(e.message);
    }
  }
  return (
    <article className="task">
      <div className="row">
        <Tile app={task} />
        <div>
          <b>{names[task.kind]}</b>
          <small>{task.due_date}</small>
        </div>
        <div className="flex flex-wrap gap-2">
          <button className="dark" onClick={() => act("done")}>
            ✓ Done
          </button>
          <button onClick={() => act("snooze")}>Snooze 1d</button>
          <button onClick={() => act("skip")}>Skip</button>
        </div>
      </div>
      <details>
        <summary>View draft or reminder</summary>
        <p>{task.message_draft}</p>
        <Copy text={task.message_draft} />
      </details>
      {error && <p role="alert">{error}</p>}
    </article>
  );
}
export function Today() {
  const state = useLoad("/today"),
    d = state.data;
  if (!d) return <State {...state} />;
  const count = d.overdue.length + d.today.length;
  return (
    <>
      <header>
        <div>
          <small>
            {new Date(d.date + "T12:00:00").toLocaleDateString("en-GB", {
              weekday: "long",
              day: "numeric",
              month: "long",
            })}
          </small>
          <h1>Today</h1>
        </div>
        <Link className="primary" to="/new">
          + Add application
        </Link>
      </header>
      <section className="banner">
        <div>
          <h2>
            {count
              ? count + " follow-up" + (count === 1 ? "" : "s") + " due"
              : "You’re all caught up"}
          </h2>
          <p>
            {d.overdue.length} overdue · {d.today.length} today ·{" "}
            {d.upcoming.length} in the next 7 days
          </p>
        </div>
        <span aria-hidden="true">↗</span>
      </section>
      {["overdue", "today", "upcoming", "stale"].map(
        (group) =>
          d[group].length > 0 && (
            <section className={group} key={group}>
              <h2>
                {
                  {
                    overdue: "Overdue",
                    today: "Due today",
                    upcoming: "Next 7 days",
                    stale: "No recent activity",
                  }[group]
                }{" "}
                <em>{d[group].length}</em>
              </h2>
              {d[group].map((t) =>
                group === "stale" ? (
                  <article key={t.application_id}>
                    <Tile app={t} />
                  </article>
                ) : (
                  <Task key={t.id} task={t} refresh={state.refresh} />
                ),
              )}
            </section>
          ),
      )}
    </>
  );
}
export function Move({ app, refresh }) {
  const [stage, choose] = useState(app.status),
    [error, set] = useState("");
  return (
    <form
      className="move"
      onSubmit={async (e) => {
        e.preventDefault();
        try {
          await api("/applications/" + app.id + "/move", {
            status: stage,
            interview_date:
              e.target.elements.namedItem("interview")?.value || null,
          });
          refresh();
        } catch (e) {
          set(e.message);
        }
      }}
    >
      <select
        aria-label={"Stage for " + app.company}
        value={stage}
        onChange={(e) => choose(e.target.value)}
      >
        {stages.map((s) => (
          <option key={s}>{s}</option>
        ))}
      </select>
      {["Interview", "Screening"].includes(stage) && stage !== app.status && (
        <label>
          Interview date
          <input type="date" name="interview" />
        </label>
      )}
      <button disabled={stage === app.status}>Move</button>
      {error && <p role="alert">{error}</p>}
    </form>
  );
}
export function Board() {
  const state = useLoad("/applications");
  if (!state.data) return <State {...state} />;
  return (
    <>
      <header>
        <h1>Board</h1>
        <Link className="primary" to="/new">
          + Add application
        </Link>
      </header>
      <div className="board">
        {stages.map((stage) => {
          const list = state.data.filter((a) => a.status === stage);
          return (
            <section key={stage}>
              <h2>
                {stage} <em>{list.length}</em>
              </h2>
              {!list.length && <p>No applications yet</p>}
              {list.map((a) => (
                <article key={a.id}>
                  <Tile app={a} />
                  <Move app={a} refresh={state.refresh} />
                </article>
              ))}
            </section>
          );
        })}
      </div>
    </>
  );
}
import { Detail, Editor, Settings } from "./Pages";
import { lazy, Suspense } from "react";
const Stats = lazy(() => import("./Stats"));
export default function App() {
  const state = useLoad("/session"),
    [active, set] = useState();
  if (!state.data) return <State {...state} />;
  const space = active === undefined ? state.data.workspace : active;
  if (!space) return <Entry update={set} />;
  return (
    <BrowserRouter>
      <div className="layout">
        <aside>
          <Brand />
          <nav>
            {[
              ["/", "Today"],
              ["/board", "Board"],
              ["/stats", "Stats"],
              ["/settings", "Settings"],
            ].map(([to, label]) => (
              <NavLink key={to} to={to}>
                {label}
              </NavLink>
            ))}
          </nav>
          <footer>
            <b>{space === "demo" ? "Shared Demo" : "Private"}</b>
            <button
              onClick={async () => {
                await api("/logout", {});
                window.location.assign("/");
              }}
            >
              Sign out
            </button>
          </footer>
        </aside>
        <main>
          {space === "demo" && (
            <p className="hint">
              Demo · Shared workspace. Use fictional data only.
            </p>
          )}
          <Routes>
            <Route path="/" element={<Today />} />
            <Route path="/board" element={<Board />} />
            <Route path="/new" element={<Editor />} />
            <Route path="/application/:id" element={<Detail />} />
            <Route
              path="/stats"
              element={
                <Suspense fallback={<p>Loading…</p>}>
                  <Stats />
                </Suspense>
              }
            />
            <Route path="/settings" element={<Settings />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}
