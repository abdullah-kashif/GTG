"use strict";
(() => {
const by=id=>document.getElementById(id), params=new URL(location.href).searchParams;
const storageKey="gtg-project-catalogue-v1", idPattern=/^[a-z0-9-]{1,64}$/;
let refs=[];
try{
 const data=JSON.parse(sessionStorage.getItem(storageKey)||"[]");
 if(Array.isArray(data))refs=[...new Set(data.filter(v=>typeof v==="string"&&idPattern.test(v)))].slice(0,25);
}catch{}
function updateCount(){document.querySelectorAll("[data-rfq-count]").forEach(n=>{n.textContent=refs.length?" ("+refs.length+")":"";});}
function persist(){try{sessionStorage.setItem(storageKey,JSON.stringify(refs));return true;}catch{return false;}}
function removeReference(id){if(!id)return;refs=refs.filter(x=>x!==id);persist();updateCount();}
const buttons=[...document.querySelectorAll("[data-add-reference]")];
if(buttons.length){
 const status=document.createElement("p");status.className="status-line";status.setAttribute("role","status");
 const idHolder=document.querySelector(".catalog-counter")||buttons[0].closest(".model-cards")?.parentElement||buttons[0].parentElement;
 idHolder.append(status);
 const updateButtons=()=>buttons.forEach(btn=>{const chosen=refs.includes(btn.dataset.addReference);btn.textContent=chosen?"Added to RFQ":"Add to RFQ";btn.setAttribute("aria-pressed",String(chosen));});
 for(const btn of buttons)btn.addEventListener("click",()=>{
  const id=btn.dataset.addReference;if(!idPattern.test(id))return;
  if(refs.includes(id)){removeReference(id);status.textContent="Reference removed from the RFQ.";}
  else{
   if(refs.length>=25){status.textContent="The RFQ line limit is 25. Open the form to review the current items.";return;}
   refs.push(id);
   if(!persist()){
    const link=new URL("/request-a-quote/",location.origin);link.searchParams.set("intent","bom");link.searchParams.set("reference",id);
    location.assign(link.href);return;
   }
   updateCount();status.textContent=refs.length+" equipment reference"+(refs.length===1?"":"s")+" selected. Open Request a Quote to review the lines.";
  }
  updateButtons();
 });
 updateButtons();
}
updateCount();

if(by("catalog-models")){
 const filter=["query","brand","kind","evidence","solution"].map(key=>by("catalog-"+key));
 const cards=[...document.querySelectorAll("[data-model-card]")];
 const norm=s=>s.toLowerCase().replace(/[^a-z0-9]/g,"");
 for(const [i,key] of ["q","brand","kind","evidence","solution"].entries()){
  const v=params.get(key);
  if(v&&(i===0||[...filter[i].options].some(o=>o.value===v)))filter[i].value=v;
 }
 function match(){
  const [query,brand,kind,evidence,solution]=filter.map(el=>el.value);
  const tokens=query.trim().split(/\s+/).map(norm).filter(Boolean);
  let visible=0;
  for(const c of cards){
   const found=(!brand||brand===c.dataset.brand)&&(!kind||kind===c.dataset.kind)&&(!evidence||evidence===c.dataset.evidence)&&(!solution||solution===c.dataset.solution)&&tokens.every(t=>norm(c.dataset.keywords).includes(t));
   c.hidden=!found;if(found)visible++;
  }
  by("catalog-count").textContent=visible+" model reference"+(visible===1?"":"s");
  by("catalog-no-match").hidden=visible!==0;
 }
 filter.forEach(el=>{el.addEventListener("input",match);el.addEventListener("change",match);});
 by("catalog-reset").addEventListener("click",()=>{filter.forEach(el=>el.value="");match();filter[0].focus();});
 match();
}
const form=by("project-rfq");
if(!form)return;
const path=by("project-path"), pathNote=by("project-path-note"), mainLines=by("project-lines"), assets=by("project-assets"), err=by("project-error"), summary=by("summary"), status=by("result-status");
const LONG_LIMIT=60, ASSET_LIMIT=12;
const norm=s=>s.toLowerCase().replace(/[^a-z0-9]/g,""), tx=e=>e?.value.trim()||"";
const field=(n,k)=>n.querySelector('[data-field="'+k+'"]'), af=(n,k)=>n.querySelector('[data-asset="'+k+'"]');
const types={
 "Rack server":["Processor / socket requirement","Target RAM / DIMM layout","Drives, bays, RAID or HBA","NIC speed / ports","Power, rails and support term"],
 "Storage array":["Usable capacity","Drive media and layout","Host protocol / ports","Replication / support"],
 "Network switch":["Port count and speed","PoE budget / uplinks","Optics, stacking and licences"],
 "Wireless access point":["Coverage or radio requirement","Controller / regulatory domain","Mounting / power"],
 "Firewall appliance":["Throughput / enabled features","Interfaces / HA","Subscription and term"],
 "Business laptop":["Processor, RAM and SSD","Display, image and peripherals","Warranty term"],
 "Meeting-room video bar":["Room size, platform and audio","Mounting and controller"],
 "IP phone":["Calling platform and licences","Power and provisioning"],
 "Receipt printer":["Interface and driver","Media / mounting"],
 "UPS":["Load / input and output","Runtime and redundancy"],
 "Memory / DIMM":["Capacity per DIMM","DDR generation / form factor","Speed, rank or population rule"],
 "CPU / processor":["CPU family or specification","Socket / core count / power","Heatsink and firmware dependencies"],
 "Drive / storage media":["Drive capacity and media","Interface / form factor","Endurance / encryption / caddy"],
 "RAID controller / HBA":["Controller or host bus interface","Cache / battery / backplane"],
 "Network adapter / optic":["Speed / port count","Interface, optic or connector","Wavelength / reach if applicable"],
 "Power supply / accessory":["Wattage, voltage or mechanical fit","Redundancy / cable or rails"],
 "Licence / support":["Entitlement or service level","Term, territory and coverage start"],
 "Other":["Required specification","Compatibility or service conditions"]
};
const suggestions={
 "Capacity per DIMM":["16 GB","32 GB","64 GB","128 GB"],
 "DDR generation / form factor":["DDR4 RDIMM","DDR5 RDIMM","DDR5 SODIMM"],
 "Drive capacity and media":["960 GB SSD","1.92 TB SSD","3.84 TB SSD","7.68 TB SSD"],
 "Interface / form factor":["2.5-inch SATA","2.5-inch SAS","U.2 NVMe","U.3 NVMe","M.2 NVMe"],
 "Speed / port count":["2 × 10 GbE","2 × 25 GbE","2 × 100 GbE"],
 "Port count and speed":["24 × 1 GbE","48 × 1 GbE","24 × 10 GbE","48 × 25 GbE"],
 "Warranty term":["1 year","3 years","5 years"],
 "Term, territory and coverage start":["1 year; territory to be confirmed","3 years; territory to be confirmed","5 years; territory to be confirmed"]
};
let rows={}, draft="", bom=[], specId=0;
const serverGroups=[];
const indexFetch=fetch("/rfq-models.json",{credentials:"same-origin"}).then(r=>{if(!r.ok)throw Error();return r.json();}).then(r=>{rows=r;return true;}).catch(()=>false);
const descriptions={
 upgrade:"Record the installed machine and desired target. For a new deployment, use standalone equipment lines instead.",
 bom:"Enter exact part numbers, add catalogue models or paste a list. Keep proposed alternatives distinguishable.",
 replacement:"State the affected platform, exact part if known, support scope and a non-sensitive RMA reference.",
 deployment:"For equipment already purchased, provide the origin, destination, required work and acceptance conditions."
};
const initial=params.get("intent");
if(initial&&Object.hasOwn(descriptions,initial))path.value=initial;
else if(refs.length||params.has("reference")||params.has("product")||params.has("brand"))path.value="bom";
const local=new Date();
const yy=local.getFullYear(), mm=String(local.getMonth()+1).padStart(2,"0"), dd=String(local.getDate()).padStart(2,"0");
const code="GTG-RFQ-"+yy+mm+dd+"-"+Array.from(crypto.getRandomValues(new Uint8Array(5)),b=>b.toString(16).padStart(2,"0")).join("").toUpperCase();
by("request-code").textContent=code;
function showError(message){err.textContent=message;err.hidden=false;}
function refreshDraft(){err.hidden=true;if(draft){draft="";by("result").hidden=true;}}
function updatePath(){pathNote.textContent=descriptions[path.value];form.querySelectorAll("[data-path-fields]").forEach(el=>{const on=el.dataset.pathFields===path.value;el.hidden=!on;el.querySelectorAll("input").forEach(input=>input.disabled=!on);});}
form.addEventListener("input",refreshDraft);path.addEventListener("change",updatePath);updatePath();
function labelLines(){
 const tops=[...mainLines.children], gs=[...assets.children];
 tops.forEach((n,i)=>n.querySelector("legend").textContent="Standalone equipment line "+(i+1));
 for(const [i,n] of gs.entries()){
  n.querySelector("legend").textContent="Machine "+(i+1);
  [...n.querySelector(".asset-parts").children].forEach((p,j)=>p.querySelector("legend").textContent="Machine "+(i+1)+" · upgrade line "+(j+1));
 }
 const count=form.querySelectorAll(".project-line").length;
 by("line-count").textContent=(serverGroups.length?serverGroups.length+" server proposal"+(serverGroups.length===1?"":"s")+" · ":"")+(gs.length?gs.length+" machine group"+(gs.length===1?"":"s")+" · ":"")+count+" equipment line"+(count===1?"":"s");
}
function element(tag, text, cls){
 const node=document.createElement(tag);if(text)node.textContent=text;if(cls)node.className=cls;return node;
}
function renderServerGroups(){
 const pane=by("server-rfq-groups");
 pane.replaceChildren(...serverGroups.map((group,i)=>{
  const card=element("article","","server-rfq-group");card.append(element("h3",group.title));
  const id=group.base?" · "+group.base:"";
  card.append(element("p",(group.mode==="review"?"Engineering review only":group.mode==="upgrade"?"Installed upgrade target":"Proposed new build")+id+(group.qty?" · "+group.qty+" server"+(group.qty===1?"":"s")+" · "+group.lines.length+" BOM lines":" · no automatic component selection")));
  const rem=element("button","Remove server proposal "+(i+1),"btn quiet");rem.type="button";
  rem.addEventListener("click",()=>{serverGroups.splice(i,1);renderServerGroups();refreshDraft();form.dispatchEvent(new Event("gtg-server-detached"));by("server-lookup").focus();});
  card.append(rem);return card;
 }));labelLines();
}
form.addEventListener("gtg-server-bom",e=>{
 if(serverGroups.length>=8){e.preventDefault();return;}
 const group=e.detail;
 if(!group||!Array.isArray(group.lines)||!group.title)return;
 serverGroups.push(group);renderServerGroups();refreshDraft();
});
function pickModel(host, selectCallback, installed){
 const wrap=element("details","","inline-model-picker");
 wrap.append(element("summary",installed?"Find the installed OEM model or SKU":"Look up a catalogue model or SKU"));
 const grid=element("div","","fields"), q=element("input"), filter=element("select"), select=element("select"), use=element("button",installed?"Use as installed machine":"Use on this line","btn alt");
 const live=element("p","","field-help full");
 live.setAttribute("role","status");
 q.type="search";q.maxLength=110;q.placeholder="Example: R760 or C9200L-24P-4G-E";use.type="button";
 let populated=false;
 const set=n=>{
  if(!n){live.textContent="Catalogue unavailable. Enter the details manually below.";return;}
  const brands=[...new Set(Object.values(rows).map(o=>o.brand))].sort();
  filter.replaceChildren(new Option("All catalogue OEMs",""),...brands.map(b=>new Option(b,b)));populated=true;update();
 };
 function add(text,n,cl){const l=element("label",text,cl);l.append(n);grid.append(l);}
 function update(){
  if(!populated)return;
  const tokens=q.value.trim().split(/\s+/).map(norm).filter(Boolean);
  const hits=Object.entries(rows).filter(([,m])=>(!filter.value||m.brand===filter.value)&&tokens.every(t=>norm([m.brand,m.model,m.sku,m.type,m.category].join(" ")).includes(t)));
  select.replaceChildren(new Option(hits.length?"Choose a model":"No matched models",""),...hits.map(([id,m])=>new Option(m.brand+" · "+m.model+(m.sku&&!m.model.includes(m.sku)?" · "+m.sku:""),id)));
  if(tokens.length&&hits.length===1)select.value=hits[0][0];
  use.disabled=!select.value;live.textContent=hits.length?hits.length+" catalogue match"+(hits.length===1?"":"es")+".":"No catalogue match. Enter your reference manually.";
 }
 use.disabled=true;
 add("Search make, model or SKU",q);add("Filter by OEM",filter);add("Catalogue matches",select,"full");
 grid.append(use,live);wrap.append(grid);host.append(wrap);
 wrap.addEventListener("toggle",()=>{if(wrap.open&&!populated)indexFetch.then(set);});
 q.addEventListener("input",update);filter.addEventListener("change",update);
 select.addEventListener("change",()=>{use.disabled=!select.value;});
 use.addEventListener("click",()=>{if(Object.hasOwn(rows,select.value)){selectCallback(rows[select.value],select.value);refreshDraft();wrap.open=false;wrap.querySelector("summary").focus();}});
 return wrap;
}
function showReference(target,seed,id){
 const old=target.querySelector(".picked-reference");if(old)old.remove();
 if(!seed)return;
 const box=element("div","","picked-reference");box.append(element("strong",seed.brand+" · "+seed.model));
 if(seed.specs?.length)box.append(element("p",seed.specs.join(" · ")));
 if(seed.category)box.append(element("p",seed.type+" · "+seed.category+(seed.sku?" · "+seed.sku:"")));
 const text=element("p","Reference only. Check the exact configuration and compatibility before ordering.");
 box.append(text);
 const l=element("a","View model reference","textlink");l.href="/models/"+id+"/";l.target="_blank";l.rel="noopener";l.textContent+=" (new tab)";box.append(l);target.append(box);
}
function addLine(parent,seed={},upgrade=false){
 if(form.querySelectorAll(".project-line").length>=LONG_LIMIT){showError("A draft can include at most "+LONG_LIMIT+" equipment and upgrade lines.");return;}
 const frag=by("line-template").content.cloneNode(true), n=frag.querySelector(".project-line");
 let currentType="";
 const select=field(n,"type"), sub=n.querySelector("[data-spec-fields]"), specs=n.querySelector(".line-specs");
 select.append(new Option("Not specified",""),...Object.keys(types).map(t=>new Option(t,t)));
 const cache=new Map();
 function showSpecs(){
  cache.set(currentType,[...sub.querySelectorAll("input")].map(x=>x.value));
  currentType=select.value;const vals=cache.get(currentType)||[];
  sub.replaceChildren(...(types[currentType]||[]).map((label,i)=>{
   const l=element("label",label), x=element("input");x.maxLength=160;x.dataset.spec=label;x.value=vals[i]||"";l.append(x);
   if(suggestions[label]){
    const options=element("datalist");options.id="suggested-spec-"+(++specId);
    options.append(...suggestions[label].map(v=>new Option(v,v)));x.setAttribute("list",options.id);l.append(options);
   }
   return l;
  }));specs.hidden=!currentType;
 }
 select.addEventListener("change",showSpecs);
 const picker=n.querySelector("[data-model-picker]");
 function apply(seed,id) {
  for(const k of ["brand","model","sku","type","qty","variant","category"]){
   if(seed[k]===undefined)continue;
   const f=field(n,k);
   if(k==="category"){const option=[...f.options].find(o=>o.value===seed[k]||o.text===seed[k]);f.value=option?.value||"";}
   else f.value=seed[k];
  }
  if(id)showReference(picker,seed,id);
  showSpecs();
 }
 const toggle=pickModel(picker,apply,false);
 apply(seed,seed.ref);
 if(upgrade){n.querySelector("[data-qty-label]").textContent="Quantity per machine";field(n,"role").value="Add capacity";}
 n.querySelector("[data-remove-line]").addEventListener("click",()=>{
  removeReference(n.dataset.reference);n.remove();labelLines();refreshDraft();
  const btn=parent.closest(".project-asset")?.querySelector("[data-add-part]")||by("add-project-line");btn.focus();
 });
 if(seed.ref)n.dataset.reference=seed.ref;
 parent.append(frag);labelLines();return {n,toggle};
}
function addAsset(seed,id){
 if(assets.children.length>=ASSET_LIMIT){showError("Use no more than "+ASSET_LIMIT+" machine groups in one RFQ.");return;}
 const frag=by("asset-template").content.cloneNode(true), n=frag.querySelector(".project-asset");
 const target=n.querySelector("[data-model-picker]"), manual=element("div","","fields installed-fields");
 const add=(k,title)=>{const l=element("label",title),f=element("input");f.maxLength=120;f.dataset.asset=k;l.append(f);manual.append(l);};
 add("brand","Installed make / OEM");add("model","Installed model / family");add("sku","Installed platform or part number, if known");
 function apply(m,id){
  for(const key of ["brand","model","sku"])af(n,key).value=m[key]||"";
  showReference(target,m,id);
 }
 pickModel(target,apply,true);
 target.append(manual);
 if(seed)apply(seed,id);
 n.querySelector("[data-add-part]").addEventListener("click",()=>{refreshDraft();addLine(n.querySelector(".asset-parts"),{},true)?.n.querySelector('[data-field="type"]').focus();});
 n.querySelector("[data-remove-asset]").addEventListener("click",()=>{n.remove();labelLines();refreshDraft();by("add-asset").focus();});
 assets.append(frag);labelLines();return n;
}
by("add-asset").addEventListener("click",()=>{refreshDraft();const n=addAsset();n?.querySelector("summary").focus();});
by("add-project-line").addEventListener("click",()=>{refreshDraft();addLine(mainLines)?.toggle.querySelector("summary").focus();});
const rawRef=params.get("reference"), mode=params.get("configure");
const candidates=[...new Set([...(rawRef&&idPattern.test(rawRef)?[rawRef]:[]),...refs])].slice(0,25);
let initialization=Promise.resolve();
if(candidates.length){
 initialization=indexFetch.then(ok=>{
  if(!ok){showError("Catalogue references could not be loaded. Enter the make, model or part number manually.");return;}
  for(const ref of candidates)if(Object.hasOwn(rows,ref)){
   if(mode==="installed"&&rawRef===ref){addAsset(rows[ref],ref);}
   else if(path.value!=="deployment"||ref===rawRef)addLine(mainLines,{...rows[ref],ref,qty:"1"});
  }
 });
}else if(params.has("product")||params.has("brand")){
 addLine(mainLines,{category:(params.get("product")||"").slice(0,100),brand:(params.get("brand")||"").trim().slice(0,100)});
}
initialization.finally(()=>{by("prepare-project-rfq").disabled=false;});
labelLines();
if(location.hash==="#bulk-entry")by("bulk-entry").open=true;
by("bulk-add").addEventListener("click",()=>{
 const values=tx(by("bulk-codes")).split(/\r?\n/).filter(s=>s.trim());if(!values.length){by("bulk-status").textContent="Enter at least one part number first.";return;}
 const lines=values.map((l,i)=>{
  const [code,qty="1",...rest]=l.split(",").map(x=>x.trim());
  return {code,qty,i,ok:!!code&&code.length<=120&&/^\d{1,6}$/.test(qty)&&Number(qty)>0&&Number(qty)<=100000&&!rest.length};
 });
 const invalid=lines.find(r=>!r.ok);
 if(invalid){by("bulk-status").textContent="Check line "+(invalid.i+1)+": use a part number, optionally followed by a comma and a whole-number quantity.";return;}
 if(form.querySelectorAll(".project-line").length+lines.length>LONG_LIMIT){by("bulk-status").textContent="This exceeds the "+LONG_LIMIT+"-line limit. No lines were added.";return;}
 refreshDraft();
 indexFetch.then(()=>{
  if(form.querySelectorAll(".project-line").length+lines.length>LONG_LIMIT){by("bulk-status").textContent="The current draft is at its line limit. No lines were added.";return;}
  for(const {code,qty} of lines){
   const found=Object.entries(rows).find(([,m])=>m.sku&&m.sku.toUpperCase()===code.toUpperCase());
   addLine(mainLines,found?{...found[1],ref:found[0],sku:found[1].sku,qty}:{sku:code,qty});
  }
  by("bulk-status").textContent=lines.length+" line"+(lines.length===1?"":"s")+" added. Review the model and quantities above.";
  by("bulk-codes").value="";
 });
});
function getLine(n){
 const values=Object.fromEntries([...n.querySelectorAll("[data-field]")].map(x=>[x.dataset.field,(x.dataset.field==="category"?x.value?x.selectedOptions[0].text:"":x.value).trim()]));
 values.specs=[...n.querySelectorAll("[data-spec]")].filter(x=>tx(x)).map(x=>[x.dataset.spec,tx(x)]);
 return values;
}
function hasLine(o){return ["brand","model","sku","type","variant","category"].some(k=>o[k])||o.specs.length;}
function writeLine(out,o,i,groupQty){
 out.push(i+". "+([o.brand,o.model].filter(Boolean).join(" ")||o.sku||o.type||o.category||"Specification-led item"));
 const rows=[["Part number",o.sku],["Equipment type",o.type],["Product family",o.category],["Line purpose",o.role],["Selection rule",o.policy],["Variant / constraints",o.variant]];
 const q=Number(o.qty||1);
 if(groupQty){rows.push(["Quantity per machine",q],["Total for this machine group",q*groupQty]);}
 else rows.push(["Quantity",q]);
 for(const [key,val] of [...rows,...o.specs])if(val)out.push("   "+key+": "+val);
}
form.addEventListener("submit",e=>{
 e.preventDefault();const values=new FormData(form), read=k=>String(values.get(k)||"").trim(), key=path.value;
 if(!read("company")||!read("site")){showError("Enter the company and delivery or deployment site.");return;}
 const items=[...mainLines.children].map(getLine).filter(hasLine);
 const installed=[...assets.children].map(n=>({nodes:n,brand:tx(af(n,"brand")),model:tx(af(n,"model")),sku:tx(af(n,"sku")),label:tx(af(n,"label")),qty:Number(tx(af(n,"qty"))||1),baseline:tx(af(n,"baseline")),target:tx(af(n,"target")),lines:[...n.querySelector(".asset-parts").children].map(getLine).filter(hasLine)})).filter(a=>a.brand||a.model||a.sku||a.baseline||a.target||a.lines.length);
 if(installed.some(a=>!a.model&&!a.sku&&!a.baseline)){showError("For each machine group, enter the installed model, platform number or existing configuration.");return;}
 if(!read("details")&&!read("context_"+key)&&!read("scope_"+key)&&!items.length&&!installed.length&&!serverGroups.length){showError("Describe the project, reference an approved requirement or add equipment.");return;}
 const out=["GTG TEST RFQ — NOT SENT","GTG request code: "+code,"Buyer reference: "+(read("buyer_reference")||"Not specified"),"","Company: "+read("company"),"Site: "+read("site"),"Requirement: "+path.selectedOptions[0].text,"Target date: "+(read("target_date")||"Not specified"),"OEM policy: "+read("brand_policy"),"Delivery scope: "+read("delivery_scope")];
 for(const k of ["context_"+key,"scope_"+key])if(read(k)){
  const label=form.elements.namedItem(k).closest("label").childNodes[0].textContent.trim();out.push(label+": "+read(k));
 }
 out.push("","Project details:",read("details")||"Not specified");
 bom=[];
 const toBOM=(o,group="",installed="",machines=1)=>[code,read("buyer_reference"),group,installed,machines,o.role,o.brand,o.model,o.sku,o.type,Number(o.qty||1),Number(o.qty||1)*machines,o.policy,[...o.specs.map(([k,v])=>k+": "+v),o.variant].filter(Boolean).join(" | ")];
 for(const [i,g] of serverGroups.entries()){
  out.push("","SERVER PROPOSAL "+(i+1)+" — "+g.title,"Configuration route: "+(g.mode==="review"?"Engineering review only":g.mode==="upgrade"?"Installed upgrade target, not purchase quantities":"Proposed new server build"),"Platform part number: "+(g.base||"Not verified"),"Workload: "+g.workload,"Rules revision: "+g.revision);
  if(g.qty)out.push("Identical servers: "+g.qty);
  for(const l of g.lines){
   const total=l.units===null?null:l.units*g.qty;
   out.push("   "+l.layer+" — "+l.label+" | "+(l.pid||"No orderable part number assigned")+(total===null?"":" | "+l.units+" per server / "+total+" total")+" | "+l.status,"      "+l.detail);
   bom.push([code,read("buyer_reference"),"Server proposal "+(i+1),[g.model,g.base].filter(Boolean).join(" "),g.qty,g.mode==="upgrade"?"Target only":"New server proposal",g.brand,l.label,l.pid,l.layer,l.units??"",total??"",l.status,l.detail]);
  }
  for(const note of g.notes)out.push("   Review: "+note);
  for(const url of g.source)out.push("   OEM source: "+url);
 }
 for(const [i,a] of installed.entries()){
  out.push("","MACHINE "+(i+1)+(a.label?" — "+a.label:""),"Installed platform: "+([a.brand,a.model].filter(Boolean).join(" ")||"See existing configuration"),"Machine quantity: "+a.qty);
  if(a.sku)out.push("Installed platform / part number: "+a.sku);
  if(a.baseline)out.push("Installed configuration: "+a.baseline);
  if(a.target)out.push("Target outcome / configuration: "+a.target);
  out.push("Upgrade lines:");
  if(!a.lines.length)out.push("None entered. Technical scoping requested.");
  a.lines.forEach((line,j)=>{writeLine(out,line,j+1,a.qty);bom.push(toBOM(line,a.label||"Machine "+(i+1),[a.brand,a.model,a.sku].filter(Boolean).join(" "),a.qty));});
 }
 out.push("","Standalone equipment lines:");
 if(!items.length)out.push("None entered.");
 items.forEach((o,i)=>{writeLine(out,o,i+1,0);bom.push(toBOM(o));});
 by("project-bom").hidden=bom.length===0;
 out.push("","Quotation review: validate dependencies, exact part IDs, warranty, availability and approved substitutions. No prices, stock or compatibility are confirmed in this draft.");
 draft=out.join("\n");summary.textContent=draft;by("result").hidden=false;status.textContent="Draft prepared. No enquiry was sent.";summary.focus();
});
by("project-copy").addEventListener("click",async()=>{
 if(!draft)return;
 try{await navigator.clipboard.writeText(draft);status.textContent="Draft copied.";}
 catch{const range=document.createRange();range.selectNodeContents(summary);const sel=window.getSelection();if(sel){sel.removeAllRanges();sel.addRange(range);}status.textContent="Draft selected. Use your browser’s copy command.";}
});
function download(content,name,type){
 const url=URL.createObjectURL(new Blob([content],{type}));
 const a=document.createElement("a");a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
 status.textContent="Download requested. No enquiry was sent.";
}
by("project-download").addEventListener("click",()=>{
 if(draft)download(draft+"\n",code+".txt","text/plain;charset=utf-8");
});
by("project-bom").addEventListener("click",()=>{
 if(!draft||!bom.length)return;
 const header=["GTG request code","Buyer reference","Machine group","Installed platform","Machines","Purpose","OEM","Model","Part number","Equipment type","Quantity per machine or standalone","Total quantity","Selection rule","Specifications and notes"];
 const safe=v=>{
  let value=String(v);
  if(typeof v==="string"&&/^(?:[\s\u0000-\u001f]*[=+@-]|[\t\r\n])/.test(value))value="'"+value;
  return '"'+value.replaceAll('"','""')+'"';
 };
 const csv=[header,...bom].map(row=>row.map(safe).join(",")).join("\r\n");
 download("\ufeff"+csv+"\r\n",code+"-BOM.csv","text/csv;charset=utf-8");
});
})();
