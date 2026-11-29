import { sha256 } from '@noble/hashes/sha256'
import { md5 } from '@noble/hashes/legacy'
import { bytesToHex } from '@noble/hashes/utils'

export const voyage = 'VOY-2026-MED09'
export const count = 6000
export const sample = [42, 1888, 4512, 236, 784, 1205, 2189, 2670, 3104, 3791, 5063, 5892].map(n => n - 1)
const names = ['Sofia Rossi', 'James Bennett', 'Amelia Chen', 'Luca Moretti', 'Isabella Costa', 'Oliver Reed', 'Anika Patel', 'Elias Laurent', 'Maya Torres', 'Noah Fischer', 'Clara Novak', 'Hugo Silva']
const first = ['Elena', 'Marco', 'Imani', 'Samir', 'Ava', 'Daniel', 'Priya', 'Nina', 'Ravi', 'Jules', 'Mia']
const last = ['Vega', 'Conti', 'Silva', 'Khan', 'Evans', 'Kim', 'Singh', 'Haddad', 'Costa', 'Roy', 'Klein', 'Cruz', 'Park']
const digest = value => bytesToHex(sha256(value))
const photo = value => bytesToHex(md5(value))
function hashed(row) {
  const { hash, ...fields } = row
  return { ...fields, hash: digest(JSON.stringify(fields, Object.keys(fields).sort())) }
}
export function merkle(rows) {
  let layer = rows.map(row => row.hash).sort()
  while (layer.length > 1) {
    const parents = []
    for (let i = 0; i < layer.length; i += 2) parents.push(digest(layer[i] + (layer[i + 1] ?? layer[i])))
    layer = parents
  }
  return layer[0]
}
export function event(time, source, severity, message, extra = {}) {
  return { time, source, severity, message, ...extra }
}
function append(s, entries) {
  return [...s.events, ...entries].slice(-300)
}
export function initial(now = Date.now()) {
  const shore = Array.from({ length: count }, (_, i) => {
    const id = 'GST-' + (100001 + i)
    const name = names[sample.indexOf(i)] ?? first[i % first.length] + ' ' + last[Math.floor(i / first.length) % last.length]
    return hashed({ id, voyage, name, cabin: String(7 + i % 6) + String(100 + Math.floor(i / 2) % 650), balance: ((i * 5731) % 250000 + 3500) / 100, status: 'SETTLED', kyc: photo('photo_blob_' + id) })
  })
  return { shore, ship: shore.slice(), online: true, seconds: 179, buffer: [], issues: {}, tick: 0, runs: 1, checked: now,
    events: [event(now - 2300, 'Shore MongoDB', 'INFO', 'Voyage manifest loaded · 6,000 passenger records'),
      event(now - 1500, 'Couchbase', 'INFO', 'Ship edge checkpoint acknowledged · buffer empty'),
      event(now, 'Ship Oracle', 'OK', 'Merkle roots matched · 6,000 / 6,000 records synchronized')] }
}
function inject(s, kind, now) {
  const financial = kind === 'finance'
  const indices = financial ? sample.slice(0, 2) : [sample[2]]
  const shore = s.shore.slice(), issues = { ...s.issues }, entries = [], buffer = [...s.buffer]
  for (const i of indices) {
    if (issues[i]) continue
    const row = shore[i]
    const code = financial ? 'ERR-FIN-001' : 'ERR-KYC-002'
    const severity = financial ? 'CRITICAL' : 'HIGH'
    if (financial && row.status === 'FAILED_SETTLEMENT') continue
    shore[i] = hashed(financial ? { ...row, status: 'FAILED_SETTLEMENT' } : { ...row, kyc: photo(row.kyc + '-replacement') })
    issues[i] = { since: now, code, severity }
    entries.push(event(now, 'Shore MongoDB', severity, code + ' · ' + (financial ? 'Financial settlement dropped' : 'KYC photo mismatch · Gangway Diversion Risk'), { i, code }))
    if (!s.online) buffer.push({ i, time: now })
  }
  return { ...s, shore, issues, buffer, events: append(s, entries) }
}
function check(s, now, heal) {
  if (!s.online) return s
  const match = merkle(s.shore) === merkle(s.ship)
  const entries = [], ship = s.ship.slice(), issues = { ...s.issues }
  if (!match && heal) {
    for (const i of Object.keys(issues)) {
      ship[i] = s.shore[i]
      entries.push(repairEvent(s, i, now))
      delete issues[i]
    }
  }
  const ok = match || (heal && merkle(s.shore) === merkle(ship))
  entries.push(event(now, 'Ship Oracle', ok ? 'OK' : 'WARN', ok ? 'Merkle roots matched · 6,000 / 6,000 records synchronized' : 'Merkle roots diverged · ' + Object.keys(issues).length + ' records require reconciliation'))
  return { ...s, ship, issues, seconds: 179, checked: now, runs: s.runs + 1, events: append(s, entries) }
}
function repairEvent(s, i, now) {
  const elapsed = Math.max(0, (now - s.issues[i].since) / 1000)
  return event(now, 'Ship Oracle', 'OK', s.shore[i].id + ' · replay verified in ' + elapsed.toFixed(1) + 's · ' + (elapsed < 180 ? 'within 3-min SLA' : '3-min SLA exceeded'), { repairedIndex: Number(i) })
}
export function reducer(s, a) {
  const now = a.now
  switch (a.type) {
    case 'finance': case 'kyc': return inject(s, a.type, now)
    case 'check': return check(s, now, false)
    case 'heal': {
      if (!s.online || !s.issues[a.i]) return s
      const ship = s.ship.slice(), issues = { ...s.issues }
      ship[a.i] = s.shore[a.i]
      delete issues[a.i]
      return { ...s, ship, issues, events: append(s, [repairEvent(s, a.i, now)]) }
    }
    case 'resetFinance': {
      if (!s.online || sample.slice(0, 2).some(i => s.issues[i])) return s
      const ship = s.ship.slice(), shore = s.shore.slice()
      for (const i of sample.slice(0, 2)) ship[i] = shore[i] = hashed({ ...shore[i], status: 'SETTLED' })
      return { ...s, ship, shore, events: append(s, [event(now, 'Shore MongoDB', 'INFO', 'Settlement scenario reset · both folios settled on shore and ship')]) }
    }
    case 'toggle': {
      if (s.online) return { ...s, online: false, events: append(s, [event(now, 'Edge RocksDB', 'WARN', 'Satellite offline · store-and-forward enabled')]) }
      return check({ ...s, online: true, buffer: [], events: append(s, [event(now, 'Edge RocksDB', 'INFO', 'Link restored · replayed ' + s.buffer.length + ' buffered events')]) }, now, true)
    }
    case 'tick': {
      const tick = s.tick + 1
      if (!s.online) {
        if (tick % 3) return { ...s, tick }
        return { ...s, tick, buffer: [...s.buffer, { time: now, kind: 'edge checkpoint' }], events: append(s, [event(now, 'Edge RocksDB', 'INFO', 'Edge checkpoint queued · waiting for satellite uplink')]) }
      }
      if (s.seconds <= 1) return check({ ...s, tick }, now, true)
      const events = tick % 15 ? s.events : append(s, [event(now, 'Couchbase', 'INFO', 'Edge heartbeat acknowledged · 600 ms RTT')])
      return { ...s, tick, seconds: s.seconds - 1, events }
    }
    default: return s
  }
}


