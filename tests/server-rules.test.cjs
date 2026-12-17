"use strict";
const test=require("node:test"), assert=require("node:assert/strict");
const data=require("../src/server_profiles.json"), rules=require("../server-rules.js");
const c=data.profiles[0], c2=data.profiles[1], h=data.profiles[2];
const base={mode:"new",qty:"2",cpu:"4510t",sockets:"1",memory:"256",preferred:"",storage:"3",drive:"sas600",raid:"5",redundant:"yes",software:"quote",support:"3"};
test("exact part number, Unicode dash, string family, unrelated SKU and preconfigured SKU are distinct outcomes",()=>{
 for(const p of data.profiles)assert.equal(rules.match(data,p.base.toLowerCase()).profile.id,p.id);
 assert.equal(rules.match(data,"P52534‑B21").kind,"exact");
 assert.equal(rules.match(data,"HP DL380 Gen11").kind,"model");
 assert.equal(rules.match(data,"P52560-B21").kind,"identify");
 for(const s of ["P52534-B21#GTA","UCSC-C220-M7","UCSC-C220-M7N","HP DL380 Gen12","C220","unlisted"])assert.equal(rules.match(data,s).kind,"unknown");
});
test("Cisco C220 calculator generates an exact supported DIMM PID and commercial totals",()=>{
 const out=rules.propose(data,c,base);
 assert.deepEqual(out.errors,[]);
 assert.equal(out.ram.total,256);
 assert.equal(out.ram.modules,8);
 assert.equal(out.ram.pid,"UCS-MRX32G1RE3");
 assert.equal(out.lines.find(x=>x.pid==="UCS-MRX32G1RE3").units*out.qty,16);
 assert.equal(out.lines.find(x=>x.pid==="UCS-HD600G10KJ4-D").units,6);
 assert.equal(out.lines.find(x=>x.pid==="UCSC-PSU1-1200W-D").units,2);
 assert.equal(out.disk.cap,3);
});
test("Cisco C240 socket population balances across both selected CPUs",()=>{
 const out=rules.propose(data,c2,{...base,cpu:"6526y",sockets:"2",memory:"512"});
 assert.equal(out.ram.total,512);assert.equal(out.ram.perCpu,8);assert.equal(out.ram.modules,16);
});
test("HPE generation updates DIMM table; standalone memory is not issued as CTO orderable",()=>{
 const x={...base,storage:"1.4",raid:"1",drive:"sata1920",cpu:"4410y"};
 const old=rules.propose(data,h,x),fresh=rules.propose(data,h,{...x,cpu:"4510"});
 assert.equal(old.ram.pid,"P43328-B21"); assert.equal(fresh.ram.pid,"P64706-B21");
 for(const a of [old,fresh]){
  const m=a.lines.find(l=>l.layer==="Memory");
  assert.equal(m.pid,"");assert.match(m.detail,/Stand-alone reference/);assert.equal(a.disk.n,2);
 }
});
test("unmet requirements, invalid count, and unsupported HPE storage mode cannot emit a BOM",()=>{
 for(const [profile,x] of [[c,{storage:"6"}],[c,{sockets:"2"}],[c,{preferred:"16",memory:"1024"}],[c,{qty:"1e2"}],[h,{cpu:"4410y",drive:"sata960",raid:"5"}]]){
  const out=rules.propose(data,profile,{...base,...x});assert.ok(out.errors.length);assert.deepEqual(out.lines,[]);
 }
});
test("RAID 1 and 10 arithmetic and no inappropriate RAID layout",()=>{
 assert.equal(rules.usable("1",2,1.92),1.92);
 assert.equal(rules.usable("1",4,1.92),0);
 assert.equal(rules.usable("10",5,.6),0);
 assert.equal(rules.array(c,c.drives[0],"10",1.5).n,6);
 assert.equal(rules.array(c,c.drives[0],"10",3.1),null);
});
test("upgrade mode emits no orderable parts or quantities without inventory; no-local mode emits no drive line",()=>{
 const a=rules.propose(data,c,{...base,mode:"upgrade"});
 assert.equal(a.errors.length,0);
 assert.ok(a.lines.every(l=>!l.pid&&l.units===null));assert.match(a.notes[0],/not incremental purchase quantities/);
 const b=rules.propose(data,c,{...base,raid:"external",storage:"",drive:""});
 assert.equal(b.disk,null);assert.equal(b.lines.find(l=>l.pid===c.drives[0].pid),undefined);
 assert.ok(b.lines.some(l=>l.layer==="Boot"));
});
test("all published source references use approved OEM hosts and data keys resolve",()=>{
 for(const p of data.profiles){
  assert.ok(p.sources.every(k=>data.sources[k]));
  assert.ok(p.cpus.every(cpu=>data.memory[cpu.memory]));
  assert.ok(p.availableBays<=p.maxBays);
 }
 for(const [,url] of Object.values(data.sources))assert.ok(["www.cisco.com","www.hpe.com"].includes(new URL(url).hostname));
});
