from pathlib import Path
import math,random,shutil
P=Path(__file__).resolve().parent.parent/'assets/images';P.mkdir(exist_ok=True,parents=True)
# Original GTG mark: nested open gateway frames; the break represents access and movement.
mark='<path d="M9 10H46V20H19V44H45V54H9Z" fill="#7357ED"/><path d="M29 24H55V54H44V35H29Z" fill="#22B6E6"/><path d="M31 39H41V49H31Z" fill="#9B8CFF"/>'
(P/'gtg-mark.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">'+mark+'</svg>')
for name,dark in [('gtg-logo',False),('gtg-logo-reversed',True)]:
 col='#F5F7FF' if dark else '#141832';secondary='#B9C5F4' if dark else '#52617A'
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="337" height="86" viewBox="0 0 337 86"><g transform="translate(5 8) scale(1.08)">{mark}</g><text x="82" y="43" font-family="Arial,sans-serif" font-weight="800" font-size="43" letter-spacing="-2" fill="{col}">GTG</text><path d="M180 12V68" stroke="#7357ED" stroke-width="1.5"/><text x="196" y="31" fill="{col}" font-weight="700" font-size="16" font-family="Arial,sans-serif">GLOBAL TRADE</text><text x="196" y="52" fill="{col}" font-weight="700" font-size="16" font-family="Arial,sans-serif">GATEWAY</text><text x="196" y="68" fill="{secondary}" font-size="9.5" font-family="Arial,sans-serif">(PRIVATE) LIMITED</text></svg>'
 (P/f'{name}.svg').write_text(s, encoding="utf-8")
for f,n in [('/usr/share/fonts/truetype/artifacts/space-grotesk/SpaceGrotesk_700Bold.ttf','space-bold.ttf'),('/usr/share/fonts/truetype/artifacts/dm-sans/DMSans_400Regular.ttf','dm-regular.ttf'),('/usr/share/fonts/truetype/artifacts/dm-sans/DMSans_700Bold.ttf','dm-bold.ttf')]:
 target=P.parent/'fonts'/n
 target.parent.mkdir(parents=True, exist_ok=True)
 if not target.exists():
  if not Path(f).is_file():raise FileNotFoundError('Missing bundled font: '+str(target))
  shutil.copyfile(f,target)
# Brand-specific technology illustrations: bright technical linework on twilight indigo.
def save(name,art,w=720,h=420):
 s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>
 <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%"><stop stop-color="#202347"/><stop offset="1" stop-color="#11162D"/></linearGradient><linearGradient id="metal" x1="0%" y1="0%" x2="0%" y2="100%"><stop stop-color="#65728E"/><stop offset="1" stop-color="#202C4D"/></linearGradient><linearGradient id="side" x1="0%" y1="0%" x2="100%" y2="100%"><stop stop-color="#304F6F"/><stop offset="1" stop-color="#18223C"/></linearGradient><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#9B8CFF" opacity=".17"/></pattern></defs><rect width="{w}" height="{h}" fill="url(#bg)"/><rect width="{w}" height="{h}" fill="url(#dots)"/><path d="M0 {h*.82:.1f}L{w*.61:.1f} {h*.36:.1f} {w} {h*.66:.1f}" stroke="#7357ED" stroke-width="1.1" fill="none" opacity=".44"/><path d="M0 {h*.93:.1f}L{w*.61:.1f} {h*.47:.1f} {w} {h*.77:.1f}" stroke="#22B6E6" stroke-width="1.1" fill="none" opacity=".35"/>{art}<path d="M24 50V24H50M{w-50} {h-24}h26v-26" fill="none" stroke="#22B6E6" stroke-width="2"/></svg>'''
 (P/f'{name}.svg').write_text(s, encoding="utf-8")
def server(x,y,w,h,bays=10):
 s=f'<path d="M{x} {y}l36 -26h{w}l-36 26Z" fill="#53698A" stroke="#7C8CB0"/><path d="M{x+w} {y}l36 -26v{h}l-36 26Z" fill="url(#side)" stroke="#5A7197"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="url(#metal)" stroke="#8195B7" stroke-width="1.5"/>'
 for i in range(bays):
  xx=x+14+i*(w-42)/bays
  s+=f'<rect x="{xx:.1f}" y="{y+8}" width="{(w-55)/bays:.2f}" height="{h-16}" fill="#121D36" rx="2" stroke="#607798"/><path d="M{xx+4} {y+h-13}h{max(3,(w-55)/bays-8):.1f}" stroke="#627892" stroke-width="1.3"/>'
 s+=f'<circle cx="{x+w-16}" cy="{y+11}" r="3" fill="#22B6E6"/><circle cx="{x+w-16}" cy="{y+21}" r="2" fill="#9B8CFF"/>'
 return s
save('servers',''.join(server(100,118+i*63,490,53,12) for i in range(3)))
save('network',server(83,165,518,60,22)+''.join(f'<rect x="{99+i*21}" y="182" width="14" height="16" rx="1" fill="#0D172B" stroke="#B7CDDD"/><circle cx="{106+i*21}" cy="206" r="2" fill="#22B6E6"/>' for i in range(22)))
save('storage',''.join(server(100,111+i*67,490,55,16) for i in range(3)))
s='<g transform="translate(357 210) rotate(-11)"><rect x="-134" y="-134" width="268" height="268" rx="18" fill="#263E5A" stroke="#22B6E6" stroke-width="4"/>'
for i in range(12):
 a=-106+i*19;s+=f'<path d="M{a} -163v29M{a} 134v29M-163 {a}h29M134 {a}h29" stroke="#9B8CFF" stroke-width="4"/>'
s+='<rect x="-101" y="-101" width="202" height="202" rx="10" fill="#273552" stroke="#8193C2" stroke-width="3"/><rect x="-61" y="-61" width="122" height="122" rx="4" fill="#12182F" stroke="#22B6E6" stroke-width="3"/><path d="M-30 -30H30V30H-30Z" fill="#7357ED" opacity=".65"/></g>'
save('accelerator',s)
s=server(95,242,490,69,9)+'<path d="M360 65 L438 100 V150 C438 189 401 214 360 236 C319 214 282 189 282 150V100Z" fill="#24385D" stroke="#22B6E6" stroke-width="3"/><rect x="336" y="131" width="48" height="38" rx="6" fill="#7357ED"/><path d="M345 131v-11a15 15 0 0 1 30 0v11" stroke="#9B8CFF" stroke-width="7" fill="none"/><circle cx="360" cy="151" r="4" fill="#12213D"/>'
save('security',s)
s=''
for j in range(3):
 x=77+j*183;y=46+j*13
 s+=f'<path d="M{x} {y}l32 -18h140l-32 18Z" fill="#587398" stroke="#8BA2C2"/><path d="M{x+140} {y}l32 -18v314l-32 18Z" fill="#172744" stroke="#557197"/><rect x="{x}" y="{y}" width="140" height="314" rx="4" fill="#223550" stroke="#92A0C9" stroke-width="2"/>'
 for i in range(10):
  yy=y+9+i*29
  s+=f'<rect x="{x+8}" y="{yy}" width="122" height="24" rx="2" fill="#111E35" stroke="#55739C"/><path d="M{x+16} {yy+7}h87m-87 6h87m-87 6h87" stroke="#344B6B" stroke-width="1.8"/><circle cx="{x+118}" cy="{yy+12}" r="2.2" fill="#22B6E6"/>'
save('racks',s)
s='<path d="M91 95h480v225H91z" fill="#131C32" stroke="#96A9CF" stroke-width="4"/><rect x="104" y="108" width="454" height="197" rx="4" fill="#263D62"/><path d="M133 271l74 -70 66 33 95 -95 122 83" fill="none" stroke="#22B6E6" stroke-width="4"/><path d="M61 331h548l-35 20H96Z" fill="#697F9C"/><rect x="530" y="205" width="69" height="118" rx="7" fill="#121B32" stroke="#9B8CFF" stroke-width="3"/><rect x="538" y="216" width="53" height="93" fill="#294773"/>'
save('workplace',s)
s='<g stroke="#8DA1C7" stroke-width="5" fill="none"><path d="M314 351L360 66l46 285M303 351h114M328 246l65 105M393 246l-65 105M340 165l40 81M380 165l-40 81"/></g><circle cx="360" cy="66" r="9" fill="#22B6E6"/>'
for rad in [40,78,119]:s+=f'<circle cx="360" cy="66" r="{rad}" stroke="#7357ED" stroke-width="2" fill="none" opacity=".55"/>'
s+=server(55,323,210,43,5)+server(457,323,201,43,5);save('telecom',s)
save('edge',server(125,166,442,66,8)+server(125,244,442,66,8)+'<g stroke="#22B6E6" stroke-width="2" fill="none"><path d="M350 166V115L178 50M350 115L530 50M350 115V45"/></g><g fill="#9B8CFF"><circle cx="178" cy="50" r="10"/><circle cx="530" cy="50" r="10"/><circle cx="350" cy="45" r="10"/></g>')
# Product/channel relationship graphic, a different graphic architecture from BMC.
s=''
nodes=[(123,120),(360,83),(596,120),(596,297),(360,339),(123,297)]
for idx,(x,y) in enumerate(nodes):
 s+=f'<path d="M360 210L{x} {y}" stroke="#7357ED" stroke-width="2.3"/><rect x="{x-39}" y="{y-25}" width="78" height="50" rx="8" fill="#1B294B" stroke="#22B6E6"/><circle cx="{x}" cy="{y}" r="10" fill="#7357ED"/>'
s+='<rect x="301" y="151" width="118" height="118" rx="24" fill="#182343" stroke="#9B8CFF" stroke-width="3"/><g transform="translate(325 175) scale(1.1)">'+mark+'</g>'
save('gateway',s)
# fallback hero: original product graphics, no BMC artwork reused.
s='<rect x="0" y="0" width="700" height="720" fill="#141832"/><g transform="translate(730 140) scale(1.12)">'+''.join(server(10,112+i*75,490,64,13) for i in range(4))+'</g>'
save('hero-fallback',s,1440,720)
# Extended data-centre product categories: original power/cooling and passive-infrastructure artwork.
power='<g><rect x="132" y="62" width="154" height="283" rx="7" fill="#223354" stroke="#96A9CF" stroke-width="2"/><rect x="146" y="76" width="126" height="42" rx="4" fill="#111C34" stroke="#64799E"/><path d="M161 99h38m-38 8h56" stroke="#22B6E6" stroke-width="3"/><g fill="#182743" stroke="#7C8DB1">'
for j in range(7):power+=f'<rect x="145" y="{130+j*28}" width="127" height="24" rx="2"/>'
power+='</g><rect x="333" y="62" width="244" height="283" rx="8" fill="#223354" stroke="#96A9CF" stroke-width="2"/><rect x="350" y="78" width="210" height="245" rx="5" fill="#111E35" stroke="#536B8F"/>'
for y in [141,260]:
 power+=f'<circle cx="455" cy="{y}" r="51" fill="#1D2E4C" stroke="#22B6E6" stroke-width="2"/><circle cx="455" cy="{y}" r="10" fill="#9B8CFF"/>'
 for k in range(5):
  a=2*math.pi*k/5;xx=455+34*math.cos(a);yy=y+34*math.sin(a)
  power+=f'<path d="M455 {y}Q{455+28*math.cos(a+.55):.1f} {y+28*math.sin(a+.55):.1f} {xx:.1f} {yy:.1f}Q{455+19*math.cos(a-.4):.1f} {y+19*math.sin(a-.4):.1f} 455 {y}Z" fill="#7357ED" opacity=".7"/>'
power+='</g>';save('power-cooling',power)
passive='<rect x="108" y="72" width="504" height="278" rx="8" fill="#1B2948" stroke="#8195B7" stroke-width="2"/><rect x="130" y="94" width="460" height="230" rx="5" fill="#101A32" stroke="#536B8F"/>'
for y in [124,189,254]:
 passive+=f'<rect x="145" y="{y}" width="430" height="33" rx="3" fill="#344765" stroke="#95A6CD"/>'
 for i in range(16):
  x=154+i*26
  passive+=f'<rect x="{x}" y="{y+8}" width="17" height="15" rx="1" fill="#111C32" stroke="#9B8CFF"/>'
for i in range(5):
 x=180+i*73
 passive+=f'<path d="M{x} 157 C{x+20} 173 {x+4} 180 {x+33} 189 M{x+33} 222 C{x+50} 241 {x+24} 239 {x+64} 254" fill="none" stroke="{["#22B6E6","#9B8CFF","#7357ED","#22B6E6","#9B8CFF"][i]}" stroke-width="4"/>'
save('passive-infrastructure',passive)
