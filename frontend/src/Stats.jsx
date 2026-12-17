import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  ResponsiveContainer,
  Tooltip,
} from "recharts";
import { State, useLoad } from "./client";
export default function Stats() {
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
