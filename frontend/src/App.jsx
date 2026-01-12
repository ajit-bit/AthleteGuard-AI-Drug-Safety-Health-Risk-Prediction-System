import React, { useEffect, useState } from "react";
import './App.css';

const API = "http://127.0.0.1:8000";

export default function App() {

  const [query, setQuery] = useState("");
  const [drug, setDrug] = useState(null);
  const [top, setTop] = useState([]);
  const [organs, setOrgans] = useState([]);
  const [timeline, setTimeline] = useState(null);
  const [decision, setDecision] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    fetch(`${API}/top-dangerous?n=10`).then(r => r.json()).then(setTop);
  }, []);

  const analyze = async () => {
    if (!query.trim()) return alert("Please enter a drug name");

    setDrug(null);
    setTimeline(null);
    setOrgans([]);
    setDecision("");
    setError("");

    const d = await fetch(`${API}/drug/${query}`).then(r=>r.json());
    if (d.status) return setError(d.status);
    setDrug(d);

    const o = await fetch(`${API}/organ-risk/${query}`).then(r=>r.json());
    if (o.organs_at_risk) setOrgans(o.organs_at_risk);

    const t = await fetch(`${API}/hospital-timeline/${query}`).then(r=>r.json());
    if (!t.status) setTimeline(t);

    const m = await fetch(`${API}/medical-decision/${query}`).then(r=>r.json());
    if (m.decision) setDecision(m.decision);
  };

  return (
    <div className="container">

      <h1>🏥 Athlete Drug Safety – Clinical Intelligence</h1>

      <div className="search-box">
        <input
          value={query}
          onChange={e=>setQuery(e.target.value)}
          placeholder="Enter drug name..."
        />
        <button onClick={analyze}>Analyze Risk</button>
      </div>

      {error && <p style={{color:"#f87171"}}>{error}</p>}

      {drug && (
        <div className={`card ${drug.danger_level}`}>

          <h2>{drug.drug}</h2>
          <p><b>Risk Score:</b> {drug.risk_score}</p>
          <p><b>Danger Level:</b> {drug.danger_level}</p>
          <p><b>Total Reports:</b> {drug.total_reports}</p>
          <p><b>Severe Cases:</b> {drug.severe_cases}</p>
          <p><b>Medical Decision:</b> {decision}</p>

          <h3>🫀 Organs at Risk</h3>
          <div className="top-list">
            {organs.map(o => <div key={o} className="mini">{o}</div>)}
          </div>

          <h3>⚠ Common Side Effects</h3>
          <ul>{drug.common_side_effects.map((x,i)=><li key={i}>{x}</li>)}</ul>

          <h3>☠ Life Threatening Risks</h3>
          <ul>{drug.life_threatening_risks.map((x,i)=><li key={i}>{x}</li>)}</ul>

          {timeline && (
            <>
              <h3>🏥 Hospital Week-Wise Progression</h3>
              <div className="top-list">
                {Object.entries(timeline).map(([week,list])=>(
                  <div key={week} className="mini">
                    <b>{week}</b>
                    <ul>{list.map((x,i)=><li key={i}>{x}</li>)}</ul>
                  </div>
                ))}
              </div>
            </>
          )}
        </div>
      )}

     

    </div>
  );
}
