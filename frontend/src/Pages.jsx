import { useState } from "react";
import { useParams, useNavigate, Link } from "react-router-dom";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  ResponsiveContainer,
  Tooltip,
} from "recharts";
import { api, State, useLoad, Copy, stages } from "./client";
import { Move } from "./App";

export function Detail() {
  const { id } = useParams(),
    state = useLoad("/applications/" + id);
  return state.data ? (
    <Editor key={id} app={state.data} refresh={state.refresh} />
  ) : (
    <State {...state} />
  );
}
export function Editor({ app, refresh }) {
  const [fields, set] = useState(
    app || { company: "", role: "", source: "other", status: "Saved" },
  );
  const [analysis, show] = useState(null),
    [error, warn] = useState(""),
    [busy, wait] = useState(false);
  const go = useNavigate();
  function bind(key) {
    return {
      value: fields[key] ?? "",
      onChange: (e) => set({ ...fields, [key]: e.target.value }),
    };
  }
  async function execute(fn) {
    wait(true);
    warn("");
    try {
      await fn();
    } catch (e) {
      warn(e.message);
    } finally {
      wait(false);
    }
  }
  function analyze() {
    execute(async () => {
      const result = await api("/jd/analyze", { text: fields.jd_text });
      show(result);
      const { company, role, location, jd_type, match_score, match_reasons } =
        result;
      set({
        ...fields,
        company: company || fields.company,
        role: role || fields.role,
        location: location || fields.location,
        jd_type,
        match_score,
        match_reasons,
      });
    });
  }
  function save(e) {
    e.preventDefault();
    execute(async () => {
      const keys = [
        "company",
        "role",
        "location",
        "source",
        "notes",
        "job_url",
        "jd_type",
        "jd_text",
        "match_score",
        "match_reasons",
      ];
      const body = Object.fromEntries(keys.map((k) => [k, fields[k]]));
      if (!app)
        Object.assign(body, {
          status: fields.status,
          applied_date: fields.applied_date || null,
          interview_date: fields.interview_date || null,
        });
      await api(
        app ? "/applications/" + app.id : "/applications",
        body,
        app ? "PATCH" : "POST",
      );
      go("/board");
    });
  }
  return (
    <>
      <Link to="/board">← Board</Link>
      <header>
        <h1>{app ? app.company : "Add application"}</h1>
      </header>
      {app && (
        <article>
          <strong>
            {app.role} · {app.status}
          </strong>
          <Move app={app} refresh={refresh} />
          <p>{app.events.map((e) => e.to_status).join(" → ")}</p>
          {app.followups.map((t) => (
            <p key={t.id}>
              {t.due_date} · {t.kind.replaceAll("_", " ")} · {t.status}
            </p>
          ))}
        </article>
      )}
      <form className="panel" onSubmit={save}>
        <h2>Job description</h2>
        <label>
          Paste a job description
          <textarea
            {...bind("jd_text")}
            maxLength={12000}
            placeholder={
              "Company: Fern Example\nRole: Java developer\nSkills: Java, SQL, Docker"
            }
          />
        </label>
        <p className="hint">
          Remove private details. When configured, analysis sends this text and
          skill names to the provider. Review suggestions before saving.
        </p>
        <button
          type="button"
          disabled={busy || !fields.jd_text?.trim()}
          onClick={analyze}
        >
          Analyze JD
        </button>
        {fields.match_score != null && (
          <article>
            <strong>
              {fields.match_score}% skill overlap · {fields.jd_type}{" "}
              {analysis && " · " + analysis.path}
            </strong>
            <p>{fields.match_reasons.join(" · ")}</p>
            {analysis && (
              <>
                <p>{analysis.seniority}</p>
                <p>{analysis.draft_message}</p>
                <Copy text={analysis.draft_message} />
              </>
            )}
          </article>
        )}
        <h2>Application details</h2>
        <div className="grid sm:grid-cols-2 gap-x-5">
          <label>
            Company
            <input required {...bind("company")} maxLength={150} />
          </label>
          <label>
            Role
            <input required {...bind("role")} maxLength={150} />
          </label>
          <label>
            Location
            <input {...bind("location")} />
          </label>
          <label>
            Job link
            <input type="url" {...bind("job_url")} />
          </label>
          <label>
            Source
            <select {...bind("source")}>
              {["referral", "linkedin", "naukri", "company_site", "other"].map(
                (s) => (
                  <option key={s} value={s}>
                    {s.replace("_", " ")}
                  </option>
                ),
              )}
            </select>
          </label>
          {!app && (
            <>
              <label>
                Status
                <select {...bind("status")}>
                  {stages.map((s) => (
                    <option key={s}>{s}</option>
                  ))}
                </select>
              </label>
              <label>
                Date applied
                <input type="date" {...bind("applied_date")} />
              </label>
              {["Screening", "Interview"].includes(fields.status) && (
                <label>
                  Interview date
                  <input type="date" {...bind("interview_date")} />
                </label>
              )}
            </>
          )}
        </div>
        <label>
          Notes
          <textarea {...bind("notes")} />
        </label>
        {error && <p role="alert">{error}</p>}
        <button className="primary" disabled={busy}>
          {busy ? "Working…" : "Save application"}
        </button>
        {app && (
          <button
            type="button"
            className="ml-2"
            onClick={() => {
              if (
                window.confirm("Delete this application and all its history?")
              )
                execute(async () => {
                  await api("/applications/" + app.id, {}, "DELETE");
                  go("/board");
                });
            }}
          >
            Delete
          </button>
        )}
      </form>
    </>
  );
}

export function Settings() {
  const state = useLoad("/settings"),
    [message, notify] = useState("");
  if (!state.data) return <State {...state} />;
  async function save(e) {
    e.preventDefault();
    const form = new FormData(e.currentTarget);
    try {
      await api(
        "/settings",
        {
          skills: form
            .get("skills")
            .split(",")
            .map((s) => s.trim())
            .filter(Boolean),
          days: Object.fromEntries(
            Object.keys(state.data.days).map((k) => [k, Number(form.get(k))]),
          ),
        },
        "PUT",
      );
      notify("Settings saved");
    } catch (e) {
      notify(e.message);
    }
  }
  return (
    <>
      <header>
        <h1>Settings</h1>
      </header>
      <form onSubmit={save} className="panel">
        <label>
          Skills, separated by commas
          <textarea name="skills" defaultValue={state.data.skills.join(", ")} />
        </label>
        <h2>Follow-up rules</h2>
        <p>
          Changes apply to future moves. Check-ins count weekdays. Other rules
          use calendar days.
        </p>
        <div className="grid sm:grid-cols-2 gap-x-5">
          {Object.entries(state.data.days).map(([name, value]) => (
            <label className="capitalize" key={name}>
              {name.replaceAll("_", " ")} (days)
              <input
                name={name}
                type="number"
                min="1"
                max="365"
                defaultValue={value}
                required
              />
            </label>
          ))}
        </div>
        <button className="primary">Save settings</button>
        <p role="status">{message}</p>
      </form>
    </>
  );
}
export function Stats() {
  const state = useLoad("/stats"),
    d = state.data;
  if (!d) return <State {...state} />;
  return (
    <>
      <header>
        <h1>Weekly stats</h1>
      </header>
      <p>
        {d.start} — {d.end}
      </p>
      <section className="banner">
        <div>
          <h2>{d.sent} applications sent</h2>
          <p>
            {d.replies} first replies recorded this week, including older
            applications
          </p>
        </div>
      </section>
      <article>
        <h2>Response rate by source</h2>
        <p>
          For applications sent this week. Screening, interview, offer and
          rejection count as replies.
        </p>
        {d.sent ? (
          <>
            <ResponsiveContainer width="100%" height={240}>
              <BarChart data={d.sources}>
                <XAxis dataKey="source" />
                <YAxis domain={[0, 100]} unit="%" />
                <Tooltip />
                <Bar dataKey="rate" fill="#18624d" radius={[6, 6, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
            {d.sources.map((s) => (
              <p key={s.source}>
                <strong>{s.source}</strong> · {s.answered} of {s.sent} ·{" "}
                {s.rate}%
              </p>
            ))}
          </>
        ) : (
          <p>No applications sent this week.</p>
        )}
      </article>
    </>
  );
}
