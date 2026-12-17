"use strict";
(async ()=>{
 const by=id=>document.getElementById(id), host=by("server-config"), form=by("project-rfq");
 if(!host||!form)return;
 const kit=window.GTGServerRules, get=k=>by("server-"+k), lookup=get("lookup"), output=get("output"), wrap=get("controls"), stat=get("status"), box=get("match"), controls=["mode","workload","quantity","cpu","sockets","memory","preferred","storage","drive","raid","redundant","software","support"];
 let rules,p=null,cur=null,appliedSignature="",showSearch=false;
 const create=(t,v,c)=>{const n=document.createElement(t);if(v)n.textContent=v;if(c)n.className=c;return n;};
 const opts=(el,rows)=>el.replaceChildren(...rows.map(([k,v])=>new Option(v,k)));
 const setStatus=v=>{stat.textContent=v;};
 const sourceLink=([label,url])=>{const a=create("a",label,"textlink");a.href=url;a.target="_blank";a.rel="noopener";return a;};
 try{const r=await fetch("/server-profiles.json",{credentials:"same-origin"});if(!r.ok||!kit)throw Error();rules=await r.json();}
 catch{setStatus("Server rules could not load. Use the project brief or manual equipment lines.");return;}
 get("find").disabled=false;
 const oem=get("oem"),family=get("family"),model=get("model");
 const kinds=source=>[...new Set(source)].map(s=>[s,s]);
 opts(oem,[["","Choose OEM"],...kinds(rules.profiles.map(x=>x.brand))]);
 oem.addEventListener("change",()=>{
  const matches=rules.profiles.filter(x=>x.brand===oem.value);
  opts(family,[["","Choose server family"],...kinds(matches.map(x=>x.family))]);family.disabled=!oem.value;
  opts(model,[["","Choose model and chassis"]]);model.disabled=true;
 });
 family.addEventListener("change",()=>{
  const matches=rules.profiles.filter(x=>x.brand===oem.value&&x.family===family.value);
  opts(model,[["","Choose model and chassis"],...matches.map(x=>[x.base,x.model+" · "+x.base+" · "+x.variant])]);model.disabled=!family.value;
 });
 model.addEventListener("change",()=>{if(model.value){lookup.value=model.value;resolve();}});
 function sockets(){
  const cpu=p.cpus.find(c=>c.id===get("cpu").value),old=get("sockets").value;
  opts(get("sockets"),Array.from({length:cpu.max},(_,i)=>[i+1,String(i+1)]));
  if(Number(old)<=cpu.max&&Number(old)>0)get("sockets").value=old;
 }
 function start(profile){
  p=profile;cur=null;appliedSignature="";box.replaceChildren();wrap.hidden=false;
  get("path").replaceChildren(create("p",p.brand+" / "+p.family),create("h3",p.model),create("p",p.base+" · "+p.variant));
  get("sources").replaceChildren(...p.sources.map(s=>sourceLink(rules.sources[s])));
  opts(get("cpu"),p.cpus.map(c=>[c.id,c.name]));sockets();
  opts(get("drive"),p.drives.map(d=>[d.id,d.name]));const fullRaid=[["1","RAID 1 (two-drive mirror)"],["5","RAID 5 (single parity)"],["10","RAID 10 (mirrored pairs)"]];
  opts(get("raid"),[...(p.software?fullRaid.slice(0,1):fullRaid),["external","No local data drives / external storage"]]);
  get("raid").value=p.software?"1":"5";get("storage").value=p.software?"0.90":"1.20";
  setStatus("");compute();
 }
 function review(title,value,profile){
  box.append(create("p",title),create("p",value,"field-help"));
  if(profile?.source)box.append(sourceLink(["HPE QuickSpecs (new tab)",profile.source]));
  const reviewButton=create("button","Add engineering review request to RFQ","btn alt");reviewButton.type="button";box.append(reviewButton);
  reviewButton.addEventListener("click",()=>{
   const payload={title:profile?.model||lookup.value.trim()||"Server specification",brand:profile?.brand||"",model:profile?.model||lookup.value.trim(),base:profile?.base||"",source:profile?.source?[profile.source]:[],mode:"review",qty:null,workload:"Not specified",revision:rules.revision,notes:[value],lines:[]};
   attach(payload,reviewButton);
  });
 }
 function resolve(){
  setStatus("");p=null;cur=null;wrap.hidden=true;box.replaceChildren();
  const hit=kit.match(rules,lookup.value);
  if(hit.kind==="exact"){start(hit.profile);return;}
  if(hit.kind==="model"){
   box.append(create("p","Model family found. Confirm the chassis before applying compatibility rules."));
   for(const profile of hit.profiles){
    const b=create("button","Use "+profile.base+" · "+profile.variant,"btn alt");b.type="button";
    b.addEventListener("click",()=>{lookup.value=profile.base;start(profile);});box.append(b);
   }
   return;
  }
  if(hit.kind==="identify"){
   review(hit.profile.model+" · "+hit.profile.base,hit.profile.variant+" An automated upgrade BOM is not available for this factory SKU.",hit.profile);return;
  }
  if(hit.kind==="unknown")review("No configuration rules found for this exact part number or model.","GTG must confirm the platform, chassis or vendor options before proposing components. Nothing has been auto-selected.");
 }
 function attach(payload,button){
  const event=new CustomEvent("gtg-server-bom",{cancelable:true,detail:payload});
  if(!form.dispatchEvent(event)){setStatus("This RFQ already has the maximum of eight server groups.");return;}
  button.disabled=true;setStatus("Added to the RFQ. Review the attached server group below.");
 }
 function compute(){
  if(!p)return;
  const read=k=>get(k).value;
  const external=read("raid")==="external";
  get("storage").disabled=external;get("drive").disabled=external;
  const x={mode:read("mode"),qty:read("quantity"),cpu:read("cpu"),sockets:read("sockets"),memory:read("memory"),preferred:read("preferred"),storage:read("storage"),drive:read("drive"),raid:read("raid"),redundant:read("redundant"),software:read("software"),support:read("support")};
  const proposal=kit.propose(rules,p,x);
  if(proposal.errors.length){
   cur=null;output.hidden=true;get("errors").hidden=false;get("errors").replaceChildren(...proposal.errors.map(v=>create("p",v)));return;
  }
  get("errors").hidden=true;output.hidden=false;
  cur={...proposal,title:p.model,brand:p.brand,model:p.model,base:p.base,workload:read("workload"),revision:rules.revision,source:p.sources.map(s=>rules.sources[s][1])};
  get("apply").disabled=appliedSignature===JSON.stringify(cur);
  get("calculation").textContent=proposal.qty+" server"+(proposal.qty===1?"":"s")+" · "+proposal.ram.total+" GB RAM per server ("+proposal.ram.modules+" × "+proposal.ram.size+" GB) · "+(proposal.disk?proposal.disk.cap+" TB theoretical usable per server": "no local data drives")+(proposal.mode==="upgrade"?" · upgrade target only":"");
  const body=get("output-lines");body.replaceChildren(...proposal.lines.map(l=>{
   const tr=create("tr"),head=create("th");head.scope="row";head.append(create("span",l.layer,"bom-layer"),create("strong",l.label));
   tr.append(head,create("td",l.pid||"Not assigned"),create("td",l.units===null?"—":String(l.units)),create("td",l.units===null?"—":String(l.units*proposal.qty)));
   const td=create("td");td.append(create("strong",l.status),create("p",l.detail));tr.append(td);return tr;
  }));get("notes").replaceChildren(...proposal.notes.map(v=>create("li",v)));
 }
 lookup.addEventListener("input",()=>{
  if(p||showSearch){p=null;cur=null;wrap.hidden=true;box.replaceChildren();setStatus("");}
  showSearch=true;
  const hit=kit.match(rules,lookup.value);
  if(hit.kind==="exact"||hit.kind==="model"||hit.kind==="identify")resolve();
 });
 lookup.addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();resolve();}});
 get("find").addEventListener("click",resolve);
 host.querySelectorAll("[data-server-preset]").forEach(n=>n.addEventListener("click",()=>{lookup.value=n.dataset.serverPreset;resolve();get("path").scrollIntoView({block:"nearest"});}));
 for(const k of controls)get(k).addEventListener("input",()=>{setStatus("");if(k==="cpu"&&p)sockets();compute();});
 get("apply").addEventListener("click",()=>{if(cur){attach(cur,get("apply"));if(get("apply").disabled)appliedSignature=JSON.stringify(cur);}});
 form.addEventListener("gtg-server-detached",()=>{appliedSignature="";compute();});
 const startRef=new URL(location.href).searchParams.get("server");
 if(startRef){lookup.value=startRef.slice(0,110);resolve();}
})();
