import React, { useEffect, useReducer, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { Activity, Anchor, ArrowDownToLine, ChevronLeft, ChevronRight, CircleCheck, Clock3, Database, FlaskConical, GitCompareArrows, Layers3, ListFilter, Pause, Play, RefreshCw, Satellite, ScanFace, ShieldAlert, Ship, Terminal, Timer, WalletCards, Waves, WifiOff, Wrench, X } from 'lucide-react'
import { initial, reducer, sample, voyage, count } from './model'
import Vessel from './Vessel'
import Scorecard, { DashboardTabs } from './Scorecard'
import './scorecard.css'
import './style.css'

const time = t => new Date(t).toISOString().slice(11,19)
const money = n => n.toLocaleString('en-US',{style:'currency',currency:'USD'})
const short = hash => hash.slice(0,7) + '…'
const pad = n => String(n).padStart(2,'0')
function Dot({tone = ''}) { return <i aria-hidden="true" className={'dot ' + tone} /> }
function CardLabel({icon: Icon, children}) { return <div className="card-label"><Icon size={16}/>{children}</div> }

function Telemetry({s, dispatch}) {
  const issues = Object.keys(s.issues).length
  const hold = !!issues || !s.online
  return <div className="metrics">
    <article className={'metric readiness ' + (hold ? 'hold' : '')}>
      <CardLabel icon={Ship}>Vessel readiness</CardLabel><Vessel hold={hold}/>
      <div className="ready-state"><div className="eyebrow state-word"><Dot/>{hold ? 'RED' : 'GREEN'}</div>
      <h2>{hold ? 'Critical' : 'Ready for'}<br/>{hold ? 'hold' : 'boarding'}</h2></div>
      <div className="metric-foot">{hold ? <ShieldAlert size={14}/> : <CircleCheck size={14}/>} {issues ? issues + ' record mismatches' : s.online ? 'All passenger records in sync' : 'Satellite link offline'}</div>
    </article>
    <article className="metric sla"><CardLabel icon={Timer}>Reconciliation SLA</CardLabel>
      <div className="time-line"><strong className="timer">{pad(Math.floor(s.seconds/60))}<span>:</span>{pad(s.seconds%60)}</strong><span className="muted mono tiny">{s.online ? 'remaining' : 'paused'}</span></div>
      <div className="sla-track"><i style={{width: (s.seconds/179*100)+'%'}} /></div>
      <button className="run" disabled={!s.online} onClick={()=>dispatch('check')}><RefreshCw size={14}/>Run 3-Min Merkle Check Now</button>
    </article>
    <article className="metric bandwidth"><div className="flex items-center justify-between gap-2"><CardLabel icon={Satellite}>Satellite bandwidth</CardLabel><span className="rtt mono">{s.online ? '600 ms RTT' : 'OFFLINE'}</span></div>
      <div className="bar-label"><span>Raw delta payload</span><strong>20.4 MB</strong></div><div className="bar raw"><i/></div>
      <div className="bar-label"><span>SHA-256 Merkle digest</span><strong>1.12 MB</strong></div><div className="bar digest"><i/></div>
      <div className="savings"><ArrowDownToLine size={14}/><b>94.5%</b> bandwidth saved</div>
    </article>
  </div>
}
function Scenario({icon: Icon, title, meta, action, disabled, active, tone = '', children}) {
  return <button className={'scenario ' + tone} onClick={action} disabled={disabled} aria-pressed={active}>
    <span className="scenario-icon"><Icon size={20}/></span><span className="scenario-copy"><strong>{title}</strong><small>{meta}</small></span>{children}
  </button>
}
function Scenarios({s, dispatch}) {
  const finActive = sample.slice(0,2).some(i=>s.issues[i])
  const finDone = !finActive && s.shore[sample[0]].status === 'FAILED_SETTLEMENT'
  return <section className="panel scenarios"><div className="section-heading"><h2><FlaskConical/>Scenario simulator</h2><span className="quiet-label"><Dot tone="orange"/>Demo controls</span></div>
    <div className="scenario-grid">
      <Scenario tone="finance" icon={WalletCards} title={finDone ? 'Reset financial settlement scenario' : 'Simulate 3:00 AM Financial Drop'} meta={finActive ? 'Critical alert active · ERR-FIN-001' : finDone ? 'Restore both folios for the next run' : 'Financial integrity · 2 records'} disabled={finActive || (finDone && !s.online)} action={()=>dispatch(finDone ? 'resetFinance' : 'finance')}/>
      <Scenario tone="kyc" icon={ScanFace} title="Simulate KYC Photo Mismatch" meta={s.issues[sample[2]] ? 'High alert active · ERR-KYC-002' : 'Identity verification · 1 record'} disabled={!!s.issues[sample[2]]} action={()=>dispatch('kyc')}/>
      <Scenario tone="offline" icon={WifiOff} title="Simulate Satellite Blackout" meta={'Edge RocksDB Buffer · '+s.buffer.length+' queued'} active={!s.online} action={()=>dispatch('toggle')}><span className={'toggle ' + (!s.online ? 'on' : '')}><i/></span></Scenario>
    </div></section>
}
function Replica({ship, s, rows, open}) {
  const Icon = ship ? Ship : Database
  return <article className={'replica '+(ship?'ship':'shore')}>
    <div className="replica-head"><span className="source-icon"><Icon size={19}/></span><div><h3>{ship?'Ship':'Shore'} <span>/</span> {ship?'Oracle':'MongoDB'}</h3><small>{ship?'Onboard replica':'Source of truth'}</small></div><span className="db-pill"><Dot/>{s.online || !ship ? 'Live' : 'Offline'}</span></div>
    <div className="table-scroll" tabIndex={0} aria-label={(ship?'Ship':'Shore')+' table, scroll horizontally for fingerprints'}>
    <table><thead><tr>{['Passenger','Cabin','Folio balance','Settlement','KYC MD5','SHA-256'].map(v=><th key={v}>{v}</th>)}</tr></thead>
    <tbody>{rows.map(i => {
      const row = (ship ? s.ship : s.shore)[i]
      const bad = Boolean(s.issues[i])
      const recentlyRepaired = s.events.some(event =>
        event.repairedIndex === i && Date.now() - event.time < 5000
      )
      const rowClass = bad ? 'mismatch' : recentlyRepaired ? 'just-repaired' : ''
      return <tr key={i} className={rowClass} onClick={() => open(i)}>
      <td><button className="person" onClick={e=>{e.stopPropagation();open(i)}}>{row.name}</button><small className="mono guest">{row.id}</small></td><td className="mono">{row.cabin}</td><td className="mono balance">{money(row.balance)}</td><td><span className={'settlement '+(row.status==='SETTLED'?'':'failed')} title={row.status}>{row.status==='SETTLED'?'Settled':'Failed settlement'}</span></td>
      <td className="mono hash" title={row.kyc}>{short(row.kyc)}</td><td className={'mono hash '+(bad?'alert-text':'matched-hash')} title={row.hash}>{short(row.hash)}</td></tr>})}</tbody></table>
    {!rows.length && <div className="empty"><CircleCheck size={16}/>All sample records match</div>}</div>
  </article>
}
function Records({s,open}) {
  const [filter,setFilter]=useState(false), [page,setPage]=useState(0)
  const data=filter?sample.filter(i=>s.issues[i]):sample
  const last=Math.max(0,Math.ceil(data.length/4)-1), p=Math.min(page,last)
  return <section className="panel records" id="records"><div className="section-heading"><h2><GitCompareArrows/>Passenger reconciliation</h2><button className={'filter '+(filter?'selected':'')} aria-pressed={filter} onClick={()=>{setFilter(!filter);setPage(0)}}><ListFilter size={15}/>{filter?'Mismatches only':'All sample records'}</button></div>
    <div className="replicas">{[false,true].map(ship=><Replica key={String(ship)} ship={ship} s={s} rows={data.slice(p*4,p*4+4)} open={open}/>)}</div>
    <div className="table-footer"><span>Showing <b>{data.length?p*4+1:0}–{Math.min(p*4+4,data.length)}</b> of {data.length} sample records</span><div className="pages"><button aria-label="Previous page" disabled={!p} onClick={()=>setPage(p-1)}><ChevronLeft/></button><span>{p+1} / {last+1}</span><button aria-label="Next page" disabled={p>=last} onClick={()=>setPage(p+1)}><ChevronRight/></button></div></div></section>
}
function Stream({s,open,heal}) {
  const [frozen,setFrozen]=useState(null), [filter,setFilter]=useState('All events')
  const events=(frozen??s.events).filter(e=>filter==='All events'||['HIGH','CRITICAL','WARN'].includes(e.severity))
  const log=useRef(null)
  useEffect(()=>{if(!frozen && log.current)log.current.scrollTop=log.current.scrollHeight},[events.length,events.at(-1),frozen])
  return <section className="panel stream" id="events"><div className="section-heading"><h2><Terminal/>Unified OpenTelemetry event log <span className="otel">OTel</span></h2><div className="stream-tools"><select aria-label="Filter event stream" value={filter} onChange={e=>setFilter(e.target.value)}><option>All events</option><option>Alerts only</option></select><button className="filter" onClick={()=>setFrozen(frozen?null:s.events)}>{frozen?<Play size={13}/>:<Pause size={13}/>} {frozen?'Resume':'Pause'}</button></div></div>
    <div className="logs" ref={log} tabIndex={0} aria-label="OpenTelemetry event log">{events.map((e,j)=><div key={e.time+'-'+j} className={'log '+e.severity}><time>{time(e.time)}</time><b>{e.severity}</b><span className="log-source">{e.source}</span>{e.i!=null?<button className="log-message" onClick={()=>open(e.i)}>{s.shore[e.i].id} · {e.message}</button>:<span className="log-message">{e.message}</span>}
      {e.i!=null && s.issues[e.i]?.since===e.time && <button className="heal" disabled={!s.online} onClick={()=>heal(e.i)}><Wrench size={12}/>Self-heal</button>}</div>)}
    {!events.length&&<div className="empty"><CircleCheck size={15}/>No alerts in the event stream</div>}</div></section>
}
const fields=[['Guest_ID','id'],['Name','name'],['Cabin','cabin'],['Folio_Balance','balance'],['Settlement_Status','status'],['KYC_MD5','kyc'],['SHA-256 Record_Hash','hash']]
function Inspector({s,i,close,heal}) {
  const ref=useRef(null)
  useEffect(()=>{const d=ref.current;d.showModal();return()=>d.close()},[])
  const issue=s.issues[i], row=s.shore[i], copy=s.ship[i]
  return <dialog aria-label="Passenger record comparison" ref={ref} onCancel={close} onClick={e=>{if(e.target===ref.current)close()}}>
    <div className="detail-top"><div><div className="eyebrow">Field-level diff</div><h2>{row.name}</h2><small className="mono muted">{row.id}</small></div><button aria-label="Close record comparison" onClick={close}><X size={19}/></button></div>
    <div role="status" className={'detail-status '+(issue?'error':'')}><Dot/>{issue ? issue.severity+' · '+issue.code : 'Synchronized'}</div>
    <div className="detail-grid"><b>Field</b><b>Shore MongoDB</b><b>Ship Oracle</b>{fields.map(([label,key])=><React.Fragment key={key}><strong>{label}</strong>{[row,copy].map((r,k)=><code className={row[key]!==copy[key]?'alert-text':''} key={k}>{key==='balance'?money(r[key]):r[key]}</code>)}</React.Fragment>)}</div>
    {issue && <div className="detail-action"><span>{s.online?'Replay the Shore record to Ship Oracle.':'Replay available when the satellite reconnects.'}</span><button className="run" disabled={!s.online} onClick={()=>heal(i)}><Wrench size={14}/>Trigger Idempotent Replay</button></div>}
  </dialog>
}
function App(){
  const [tab, setTab] = useState('executive')
  const [s,send]=useReducer(reducer,undefined,()=>initial()), [selected,select]=useState(null)
  const dispatch=(type,i)=>send({type,i,now:Date.now()})
  useEffect(()=>{const id=setInterval(()=>send({type:'tick',now:Date.now()}),1000);return()=>clearInterval(id)},[])
  return <><header><div className="container topbar"><a href="#top" className="brand"><span className="brand-icon"><Anchor size={22}/></span>Bridgewatch</a><span className="top-divider"/><span className="brand-sub">Fleet operations</span><div className="top-right"><span className={'link-state '+(!s.online?'down':'')}><Dot/>{s.online?'Satellite online':'Satellite offline'}</span><span className="top-divider"/><span className="utc"><Clock3 size={14}/>{time(Date.now())} UTC</span></div></div></header>
    <main id="top" className="container">
      <div className="command-hero">
        <h1><span className="hero-overline"><Waves size={17}/>Cruise Line Embarkation</span> Sync &amp; Observability Command Center</h1>
        <div className="voyage-summary">
          <div><small>Active voyage</small><strong>{voyage}</strong><span>Mediterranean</span></div>
          <Vessel hold={!s.online || Object.keys(s.issues).length > 0}/>
        </div>
      </div>
      <DashboardTabs active={tab} onChange={setTab}/>
      <section role="tabpanel" id="panel-executive" aria-labelledby="tab-executive" hidden={tab !== 'executive'}>
        <Scorecard/>
      </section>
      <section role="tabpanel" id="panel-operations" aria-labelledby="tab-operations" hidden={tab !== 'operations'}>
    <div className="telemetry-heading"><h2><Activity size={18}/>Live telemetry</h2><span className="passenger-count"><Layers3 size={14}/><b>{count.toLocaleString('en-US')}</b> total records</span></div>
    <Telemetry s={s} dispatch={dispatch}/><Scenarios s={s} dispatch={dispatch}/><Records s={s} open={select}/><Stream s={s} open={select} heal={i=>dispatch('heal',i)}/>
      </section>
    <footer><span><Anchor size={13}/>Bridgewatch <i/> Fleet operations</span><span>Last Merkle check <b>{time(s.checked)} UTC</b> · Cycle {s.runs}</span></footer></main>
    {selected!=null&&<Inspector s={s} i={selected} close={()=>select(null)} heal={i=>dispatch('heal',i)}/>}</>
}
createRoot(document.getElementById('root')).render(<App/>)



