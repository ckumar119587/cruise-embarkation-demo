import React, { useState } from 'react'
import { BarChart3, Check, Clock3, Database, GitCompareArrows, Route, Satellite, Ship, Users, WalletCards } from 'lucide-react'

const metrics = [
  {
    name: 'Reconciliation SLA', icon: Clock3, accent: 'mint',
    legacy: { value: '240', unit: 'mins', detail: '4 hours per reconciliation cycle', comparison: '240 mins (4 hrs)' },
    target: { value: '2.4', unit: 'mins', detail: '99% less reconciliation time', comparison: '2.4 mins (−99%)' },
  },
  {
    name: 'Satellite WAN bandwidth', icon: Satellite, accent: 'blue',
    legacy: { value: '20.4', unit: 'MB', detail: 'Raw payload per 5-minute delta', comparison: '20.4 MB / 5-min delta' },
    target: { value: '1.12', unit: 'MB', detail: '94.5% less data per 5-minute delta', comparison: '1.12 MB / 5-min delta (−94.5%)' },
  },
  {
    name: 'Customer satisfaction', icon: Users, accent: 'lilac',
    legacy: { value: 'High', unit: 'queue spikes', detail: 'Day-1 congestion at the gangway', comparison: 'High gangway queue spikes' },
    target: { value: '−80%', unit: 'diversions', detail: '+12 pt Day-1 NPS · +2.0% revenue lift', comparison: '80% fewer diversions · +12 pt NPS · +2.0% revenue lift' },
  },
  {
    name: 'Financial leakage & ops cost', icon: WalletCards, accent: 'gold',
    legacy: { value: '$450k', unit: 'at risk', detail: '2 major failures/yr + 4 hrs labor/voyage', comparison: '2 major settlement failures/yr ($450k risk) + 4 hrs manual labor/voyage' },
    target: { value: '$0', unit: 'leakage', detail: '<10 mins of exception handling', comparison: '$0 leakage + <10 mins exception handling' },
  },
]

const phases = [
  { title: 'Pilot Ship MVP', icon: Ship },
  { title: '20-Vessel Fleet Rollout', icon: Route },
  { title: 'Downstream Embarkation ML Feature Store', icon: Database },
]

function ModeControl({ target, setTarget }) {
  return <div className="mode-control" role="group" aria-label="View mode">
    <span className="mode-label">View mode</span>
    <button className="state-name" aria-pressed={!target} onClick={() => setTarget(false)}>
      <strong>Legacy state</strong><small>Manual 4-Hr Scripts</small>
    </button>
    <button className="mode-switch" role="switch" aria-label="Target state" aria-checked={target} onClick={() => setTarget(!target)}>
      <span />
    </button>
    <button className="state-name" aria-pressed={target} onClick={() => setTarget(true)}>
      <strong>Target state</strong><small>3-Min Merkle &amp; OTel Engine</small>
    </button>
  </div>
}

export default function Scorecard() {
  const [target, setTarget] = useState(true)
  const mode = target ? 'target' : 'legacy'
  return <div className={'scorecard ' + mode}>
    <div className="score-toolbar">
      <div><h2>Transformation scorecard</h2><p>Before vs. after transformation</p></div>
      <ModeControl target={target} setTarget={setTarget} />
    </div>
    <div className="kpi-grid">
      {metrics.map(({ name, icon: Icon, accent, ...states }) => {
        const value = states[mode]
        return <article className={'kpi-card ' + accent} key={name}>
          <div className="kpi-heading"><span className="kpi-icon"><Icon size={18}/></span><h3>{name}</h3></div>
          <div key={mode} className="kpi-result state-enter">
            <p className="kpi-number">{value.value} <span>{value.unit}</span></p>
            <p className="kpi-detail">{value.detail}</p>
          </div>
        </article>
      })}
    </div>
    <section className="panel comparison">
      <div className="section-heading"><h2><GitCompareArrows/>Operating model comparison</h2></div>
      <div className="table-scroll" tabIndex={0} aria-label="Before and after transformation">
        <table><thead><tr><th scope="col">Executive KPI</th>
          <th scope="col" className="legacy-col">Legacy state {!target && <Check size={14}/>}</th>
          <th scope="col" className="target-col">Target state {target && <Check size={14}/>}</th>
        </tr></thead>
        <tbody>{metrics.map(m => <tr key={m.name}><th scope="row">{m.name}</th>
          <td className="legacy-col"><span key={mode} className="state-enter">{m.legacy.comparison}</span></td>
          <td className="target-col"><span key={mode} className="state-enter">{m.target.comparison}</span></td></tr>)}</tbody></table>
      </div>
    </section>
    <section className="panel roadmap"><div className="section-heading"><h2><Route/>Land-and-Expand Growth Roadmap</h2></div>
      <ol>{phases.map(({title, icon: Icon}, idx) => <li key={title}>
        <span className="waypoint"><Icon size={18}/></span>
        <div><small>Phase {idx+1}</small><h3>{title}</h3></div>
      </li>)}</ol>
    </section>
  </div>
}

export function DashboardTabs({ active, onChange }) {
  const tabs = [
    { id: 'executive', label: 'Executive Value & KPI Scorecard', icon: BarChart3 },
    { id: 'operations', label: 'Live Operations & Chaos Simulator', icon: Satellite },
  ]
  function navigate(event, index) {
    let next
    if (event.key === 'Home') next = 0
    else if (event.key === 'End') next = tabs.length - 1
    else if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') next = 1 - index
    else return
    event.preventDefault()
    onChange(tabs[next].id)
    event.currentTarget.parentElement.children[next].focus()
  }
  return <div role="tablist" aria-label="Command center views" className="dashboard-tabs">
    {tabs.map(({id,label,icon: Icon},index) =>
      <button key={id} role="tab" id={'tab-' + id} aria-controls={'panel-' + id} aria-selected={id === active}
        tabIndex={active === id ? 0 : -1} onKeyDown={e => navigate(e,index)} onClick={() => onChange(id)}>
        <Icon size={18}/><span>{label}</span>
      </button>
    )}
  </div>
}

