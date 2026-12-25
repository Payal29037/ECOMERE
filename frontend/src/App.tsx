import { useEffect, useMemo, useState } from 'react';
import { Activity, ArrowUpRight, BrainCircuit, ChevronRight, Globe2, Leaf, MapPin, Network, Search, ShieldCheck, SlidersHorizontal, Sparkles, Sun, Users, Zap } from 'lucide-react';

const API = import.meta.env.VITE_API_URL || 'http://localhost:8000';
type Location = {id:string; name:string; lat:number; lng:number; vulnerability_score:number; heat_index:number; green_cover:number; population_exposure:number; energy_stress:number};
type Intervention = {id:string; name:string; description:string; carbon:number; welfare:number; equity:number; access:number; cost_lakh:number; co2_tonnes:number; beneficiaries:number; priority_score?:number};
type Overview = {pilot:string; locations:Location[]; average_vulnerability:number; intervention_count:number; data_status:string};

function Metric({label,value,sub,icon:Icon}:any) {
  return <div className="metric"><div className="metric-top"><span>{label}</span><Icon size={18}/></div><strong>{value}</strong><small>{sub}</small></div>;
}

export default function App() {
  const [overview,setOverview] = useState<Overview|null>(null);
  const [interventions,setInterventions] = useState<Intervention[]>([]);
  const [budget,setBudget] = useState(10);
  const [scenario,setScenario] = useState<any>(null);
  const [question,setQuestion] = useState('Which interventions can reduce heat risk and improve energy equity?');
  const [answer,setAnswer] = useState<any>(null);
  const [loading,setLoading] = useState(false);
  const [apiError,setApiError] = useState('');

  async function load() {
    try {
      const [o,i] = await Promise.all([fetch(`${API}/api/overview`),fetch(`${API}/api/interventions`)]);
      if(!o.ok || !i.ok) throw new Error('API request failed');
      setOverview(await o.json()); setInterventions(await i.json()); setApiError('');
    } catch { setApiError('Backend not reachable. Start the FastAPI server on port 8000.'); }
  }
  useEffect(()=>{load()},[]);
  useEffect(()=>{runScenario()},[budget]);
  async function runScenario() {
    try {
      const res=await fetch(`${API}/api/scenario`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({budget_lakh:budget})});
      if(res.ok) setScenario(await res.json());
    } catch {}
  }
  async function ask() {
    setLoading(true);
    try { const res=await fetch(`${API}/api/ask?q=${encodeURIComponent(question)}`); setAnswer(await res.json()); }
    catch { setAnswer({answer:'Could not connect to the ECOMERE API.',sources:[]}); }
    finally {setLoading(false);}
  }
  const maxRisk = useMemo(()=>Math.max(...(overview?.locations.map(x=>x.vulnerability_score)||[1])),[overview]);
  return <div className="app-shell">
    <aside className="sidebar">
      <div className="brand"><div className="brand-mark"><Leaf size={23}/></div><div><b>ECOMERE</b><small>CLIMATE INTELLIGENCE</small></div></div>
      <div className="workspace"><span className="pulse"/> LIVE DEMO ENVIRONMENT</div>
      <nav>
        <a className="active"><Activity size={17}/> Overview</a>
        <a href="#map"><MapPin size={17}/> Vulnerability map</a>
        <a href="#solutions"><Zap size={17}/> Interventions</a>
        <a href="#simulator"><SlidersHorizontal size={17}/> Scenario lab</a>
        <a href="#assistant"><BrainCircuit size={17}/> Evidence assistant</a>
      </nav>
      <div className="sidebar-bottom"><div className="mini-earth"><Globe2 size={22}/></div><p><b>A Smarter Planet.</b><br/>A Fairer Future.</p><small>INDORE PILOT · MVP 0.1</small></div>
    </aside>
    <main className="main">
      <header className="topbar"><div><span className="eyebrow">CLIMATE × HUMAN WELFARE</span><h1>Decision intelligence dashboard</h1><p>Understand risk. Prioritize action. Measure what matters.</p></div><div className="top-right"><span className="status"><i/> API-connected when available</span><div className="avatar">E</div></div></header>
      {apiError && <div className="alert"><ShieldCheck size={17}/>{apiError}</div>}
      <div className="notice"><span>DEMO DATA</span> Values on this dashboard are synthetic examples for software demonstration, not official Indore measurements.</div>
      <section className="metrics">
        <Metric label="Pilot region" value="Indore" sub="Madhya Pradesh, India" icon={Globe2}/>
        <Metric label="Average vulnerability" value={overview?`${overview.average_vulnerability}/100`:'—'} sub="Illustrative screening index" icon={Activity}/>
        <Metric label="Locations modeled" value={overview?.locations.length??'—'} sub="Synthetic demo zones" icon={MapPin}/>
        <Metric label="Interventions" value={overview?.intervention_count??'—'} sub="In the starter catalogue" icon={Leaf}/>
      </section>
      <section className="section-grid" id="map">
        <div className="panel map-panel"><div className="panel-heading"><div><span className="eyebrow">SPATIAL INTELLIGENCE</span><h2>Climate vulnerability overview</h2></div><span className="tag"><span className="dot"/> Illustrative</span></div>
          <div className="map-visual"><div className="map-grid"/><div className="map-label">INDORE · DEMO ZONES</div>
            {overview?.locations.map((l,i)=><div className="pin-wrap" key={l.id} style={{left:`${25+i*25}%`,top:`${35+(i%2)*22}%`}}><div className={`pin risk-${l.vulnerability_score>75?'high':l.vulnerability_score>65?'mid':'low'}`}><MapPin size={17}/></div><div className="pin-tooltip">{l.name}<b>{l.vulnerability_score}/100 risk</b></div></div>)}
            <div className="map-legend"><span><i className="high"/> Higher</span><span><i className="mid"/> Moderate</span><span><i className="low"/> Lower</span></div>
          </div>
          <div className="location-list">{overview?.locations.map(l=><div className="location-row" key={l.id}><div><b>{l.name}</b><small>Heat {Math.round(l.heat_index*100)} · Green cover {Math.round(l.green_cover*100)}%</small></div><strong>{l.vulnerability_score}</strong><div className="bar"><i style={{width:`${l.vulnerability_score}%`}}/></div></div>)}</div>
        </div>
        <div className="panel insight-panel"><div className="panel-heading"><div><span className="eyebrow">SYSTEM INSIGHT</span><h2>What the data suggests</h2></div><Sparkles size={19}/></div>
          <div className="insight-icon"><Sun size={24}/></div><h3>Heat resilience is a multi-dimensional challenge.</h3><p>Heat exposure, population exposure, energy stress, air quality and limited green cover are combined in a transparent screening index.</p>
          <div className="insight-stat"><span>Highest demo-zone score</span><b>{overview?`${maxRisk.toFixed(1)}/100`:'—'}</b></div>
          <div className="insight-stat"><span>Scoring method</span><b>Weighted baseline</b></div>
          <div className="insight-foot">This is a prioritization aid, not a validated health-risk prediction.</div>
        </div>
      </section>
      <section className="panel" id="solutions"><div className="panel-heading"><div><span className="eyebrow">ACTION INTELLIGENCE</span><h2>Decarbonization interventions</h2><p>Compare potential outcomes across multiple welfare dimensions.</p></div><span className="tag">4 strategies</span></div>
        <div className="intervention-grid">{(scenario?.ranked_interventions||interventions).map((x:any,i:number)=><div className="intervention" key={x.id}><div className="intervention-top"><span className="number">0{i+1}</span><span className="score">Priority {x.priority_score??'—'}</span></div><h3>{x.name}</h3><p>{x.description}</p><div className="impact-row"><span>Carbon <b>{x.carbon}</b></span><span>Welfare <b>{x.welfare}</b></span><span>Equity <b>{x.equity}</b></span></div><div className="intervention-bottom"><span>₹{x.cost_lakh} lakh demo cost</span><span><ArrowUpRight size={15}/></span></div></div>)}</div>
      </section>
      <section className="section-grid lower">
        <div className="panel" id="simulator"><div className="panel-heading"><div><span className="eyebrow">SCENARIO LAB</span><h2>Explore a budget scenario</h2><p>Change the budget to see a different intervention portfolio.</p></div><SlidersHorizontal size={19}/></div>
          <div className="budget-control"><div><span>Available budget</span><b>₹{budget} lakh</b></div><input type="range" min="2" max="20" step="0.5" value={budget} onChange={e=>setBudget(Number(e.target.value))}/><div className="range-labels"><span>₹2 lakh</span><span>₹20 lakh</span></div></div>
          {scenario?.portfolio && <div className="portfolio"><div className="portfolio-head"><b>Suggested demo portfolio</b><span>{scenario.portfolio.items.length} interventions</span></div><div className="portfolio-numbers"><div><small>Estimated spend</small><b>₹{scenario.portfolio.cost_lakh}L</b></div><div><small>Budget remaining</small><b>₹{scenario.portfolio.budget_remaining_lakh}L</b></div><div><small>Potential beneficiaries*</small><b>{scenario.portfolio.estimated_beneficiaries.toLocaleString()}</b></div></div><ul>{scenario.portfolio.items.map((x:any)=><li key={x.id}>{x.name}</li>)}</ul><small className="disclaimer">*Illustrative catalogue totals; beneficiaries may overlap. CO₂e estimates are not verified.</small></div>}
        </div>
        <div className="panel assistant" id="assistant"><div className="panel-heading"><div><span className="eyebrow">EVIDENCE-GROUNDED AI</span><h2>Ask ECOMERE</h2><p>Search the starter evidence catalogue.</p></div><BrainCircuit size={20}/></div>
          <label className="question-label">Your question</label><div className="ask-box"><Search size={17}/><input value={question} onChange={e=>setQuestion(e.target.value)} onKeyDown={e=>e.key==='Enter'&&ask()}/></div><button className="primary-btn" onClick={ask} disabled={loading}>{loading?'Searching…':'Find evidence'}<ChevronRight size={16}/></button>
          {answer&&<div className="answer"><b>Evidence response</b><p>{answer.answer}</p>{answer.sources?.map((s:any)=><a key={s.id} href={s.url} target="_blank" rel="noreferrer">{s.title} ↗</a>)}<small>{answer.mode}</small></div>}
          {!answer&&<div className="assistant-hint"><Sparkles size={16}/> Responses are grounded in the local demo catalogue. No generative model is connected yet.</div>}
        </div>
      </section>
      <footer><div className="brand-footer"><Leaf size={17}/> ECOMERE</div><span>Climate intelligence for human welfare · MVP 0.1</span><span>Built for transparent, equitable climate action.</span></footer>
    </main>
  </div>;
}
