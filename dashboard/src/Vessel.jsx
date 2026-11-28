import { useEffect, useRef } from 'react'

// Orthographic deck plan projected onto the vessel telemetry card.
export default function Vessel({ hold }) {
  const ref = useRef(null)
  useEffect(() => {
    const canvas = ref.current, ctx = canvas.getContext('2d')
    const scale = 2
    canvas.width = 264 * scale
    canvas.height = 174 * scale
    ctx.scale(scale, scale)
    const ink = hold ? '250,135,97' : '71,215,189'
    const color = a => 'rgba(' + ink + ',' + a + ')'
    const p = ([x,y,z]) => [136 - x * .86 + y * .94, 106 + x * .37 + y * .43 - z]
    function line(points, opacity, w = .85, fill) {
      ctx.beginPath()
      points.forEach((v,i) => { const [x,y] = p(v); if (i) ctx.lineTo(x,y); else ctx.moveTo(x,y) })
      if (fill) { ctx.closePath(); ctx.fillStyle = fill; ctx.fill() }
      ctx.strokeStyle = color(opacity); ctx.lineWidth = w; ctx.stroke()
    }
    const outline = (aft, bow, w, z) => [[aft, -w*.78,z],[aft+6,-w,z],[bow-31,-w,z],[bow-13,-w*.68,z],[bow,0,z],[bow-13,w*.68,z],[bow-31,w,z],[aft+6,w,z],[aft,w*.78,z]]
    function tier(low, high, tint) {
      for (let i=0;i<low.length;i++) {
        const j = (i+1)%low.length
        line([low[i], low[j], high[j], high[i]], .68,.8,tint)
      }
      line(high,.9,1,'#103b3f')
    }
    for (const r of [43,72,101]) {
      ctx.beginPath(); ctx.ellipse(136,105,r, r*.38,-.22,0,Math.PI*2); ctx.strokeStyle=color(.15); ctx.setLineDash([3,4]); ctx.stroke()
    }
    ctx.setLineDash([])
    tier(outline(-78,92,14,0), outline(-88,99,18,14),'#103538')
    for (const z of [4,8]) line(outline(-81,96,16,z).slice(4),.55)
    for (let n=0;n<4;n++) {
      const z=15+n*4.4, a=-79+n*4,b=80-n*7,w=15.5-n*1.1
      tier(outline(a,b,w,z),outline(a,b,w,z+3.5),'#0b2c32')
      for(let x=a+9;x<b-28;x+=4.6) line([[x,w+.2,z+1],[x+2,w+.2,z+1]],.8,1)
    }
    for (const x of [-33, -8]) tier(outline(x,x+16,4.5,33),outline(x-1,x+12,4,43),'#194448')
    line([[22,0,32],[22,0,51]],.8)
    line([[18,0,45],[26,0,45]],.75)
  }, [hold])
  return <canvas ref={ref} className="vessel-art" aria-hidden="true" />
}

