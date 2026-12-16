"use strict";
const by=id=>document.getElementById(id);
const nav=by("primary-nav"), mobile=by("nav-toggle");
const toggles=[...document.querySelectorAll(".nav-toggle")];
const active=()=>toggles.find(b=>b.getAttribute("aria-expanded")==="true");
function setMenu(b,open){
  b.setAttribute("aria-expanded",String(open));by(b.getAttribute("aria-controls")).hidden=!open;
}
function closeAll(except){for(const b of toggles)if(b!==except)setMenu(b,false);}
function closeNav(){closeAll();nav.classList.remove("open");mobile.setAttribute("aria-expanded","false");}
mobile.addEventListener("click",()=>{
 const open=nav.classList.toggle("open");mobile.setAttribute("aria-expanded",String(open));if(!open)closeAll();
});
for(const b of toggles)b.addEventListener("click",()=>{
 const open=b.getAttribute("aria-expanded")==="false";closeAll(b);setMenu(b,open);
});
document.addEventListener("click",e=>{if(e.target instanceof Element&&!e.target.closest(".mast"))closeNav();});
document.addEventListener("keydown",e=>{
 if(e.key!=="Escape")return;
 const open=active();
 if(open){setMenu(open,false);open.focus();return;}
 if(nav.classList.contains("open")){closeNav();mobile.focus();}
});
if(by("rfq")){
 const form=by("rfq"), result=by("result"), summary=by("summary"), status=by("result-status"), category=by("category");
 const requested=new URL(location.href).searchParams.get("product");
 if(requested&&[...category.options].some(o=>o.value===requested))category.value=requested;
 const brandField=by("brand"), requestedBrand=new URL(location.href).searchParams.get("brand");
 if(requestedBrand&&requestedBrand.trim())brandField.value=requestedBrand.trim().slice(0,100);
 const browser=by("manufacturer-browser"), filter=by("manufacturer-filter"), picker=by("manufacturer-picker"), count=by("manufacturer-count"), apply=by("manufacturer-apply");
 const manufacturerOptions=[...picker.options].filter(o=>o.value).map(o=>({value:o.value,terms:o.dataset.match}));
 const normalizeOEM=s=>s.toLowerCase().normalize("NFKD").replace(/[^a-z0-9]/g,"");
 function refreshManufacturers(){
  const words=filter.value.trim().split(/\s+/).map(normalizeOEM).filter(Boolean);
  const matches=manufacturerOptions.filter(o=>words.every(w=>normalizeOEM(o.terms).includes(w)));
  const blank=document.createElement("option");blank.value="";blank.textContent=matches.length?"Select a manufacturer":"No matching manufacturer";
  picker.replaceChildren(blank);
  for(const m of matches){const o=document.createElement("option");o.value=m.value;o.textContent=m.value;picker.append(o);}
  picker.value="";
  count.textContent=matches.length?matches.length+" matching reference"+(matches.length===1?"":"s")+".":"No match. You can type this brand directly in the RFQ.";
  apply.disabled=true;
 }
 function applyOEM(){
  if(!picker.value)return;
  brandField.value=picker.value;
  browser.open=false;
  brandField.focus();
 }
 filter.addEventListener("input",refreshManufacturers);
 filter.addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();if(picker.options.length===2){picker.selectedIndex=1;applyOEM();}}});
 picker.addEventListener("change",()=>{apply.disabled=!picker.value;});
 picker.addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();applyOEM();}});
 apply.addEventListener("click",applyOEM);
 let draft="";
 form.addEventListener("submit",e=>{
  e.preventDefault();
  const data=new FormData(form), read=name=>String(data.get(name)||"").trim();
  const empty=["company","site"].find(k=>!read(k));
  if(empty){const field=form.elements.namedItem(empty);field.setCustomValidity("Please enter a value.");field.reportValidity();return;}
  const equipmentError=by("equipment-error");
  if(!["model","variant","equipment_type","part_number","details"].some(k=>read(k))){
   equipmentError.textContent="Enter an equipment type, model, variant, part number or a short description.";
   equipmentError.hidden=false;form.elements.namedItem("equipment_type").focus();return;
  }
  equipmentError.hidden=true;
  const value=k=>read(k)||"Not specified";
  draft=["GTG TEST RFQ — NOT SENT","", "Company: "+read("company"),"Delivery site: "+read("site"),"Product family: "+category.selectedOptions[0].text,"Make / manufacturer: "+value("brand"),"Brand preference: "+read("brand_policy"),"Model: "+value("model"),"Variant / configuration: "+value("variant"),"Equipment type: "+value("equipment_type"),"OEM part number / SKU: "+value("part_number"),"Scope: "+read("scope"),"","Quantity and additional requirements:",value("details")].join("\n");
  summary.textContent=draft;result.hidden=false;status.textContent="Draft prepared. No enquiry was sent.";summary.focus();
 });
 form.addEventListener("input",e=>{if(typeof e.target.setCustomValidity==="function")e.target.setCustomValidity("");if(["model","variant","equipment_type","part_number","details"].includes(e.target.name)&&e.target.value.trim())by("equipment-error").hidden=true;});
 by("copy").addEventListener("click",async()=>{
  try{await navigator.clipboard.writeText(draft);status.textContent="Draft copied.";}
  catch{const r=document.createRange();r.selectNodeContents(summary);window.getSelection().removeAllRanges();window.getSelection().addRange(r);status.textContent="Draft selected. Use your browser’s copy command.";}
 });
 by("download").addEventListener("click",()=>{
  const url=URL.createObjectURL(new Blob([draft+"\n"],{type:"text/plain;charset=utf-8"}));
  const a=document.createElement("a");a.href=url;a.download="GTG-Test-RFQ.txt";document.body.append(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(url),1000);status.textContent="Download requested. No enquiry was sent.";
 });
}
if(by("search-form")){
 const field=by("q"), status=by("search-status"), results=by("search-results");
 const idx=fetch("/assets/data/search-index.json").then(r=>{if(!r.ok)throw Error("index");return r.json();});idx.catch(()=>{});
 const norm=s=>s.toLowerCase().normalize("NFKD").replace(/[^a-z0-9 ]/g," ").replace(/ +/g," ").trim();
 let generation=0;
 const terms=word=>word.length>4&&word.endsWith("s")?word.slice(0,-1):word;
 async function render(raw){
  const current=++generation, words=norm(raw).split(" ").filter(Boolean).map(terms);results.replaceChildren();
  if(!words.length){status.textContent="Search by a product, industry or service.";return;}
  status.textContent="Searching…";
  try{
   const items=await idx;if(current!==generation)return;
   const matches=items.map(o=>{const t=norm(o.title), b=norm(o.text+" "+o.terms+" "+o.section);
   return {o,score:words.every(k=>t.includes(k)||b.includes(k))?words.reduce((s,k)=>s+(t.includes(k)?5:1),0):0};}).filter(x=>x.score).sort((a,b)=>b.score-a.score);
   status.textContent=matches.length===0?"No results. Try a shorter equipment or service term.":matches.length+" result"+(matches.length===1?"":"s")+".";
   for(const {o} of matches){const art=document.createElement("article"), cat=document.createElement("p"), h=document.createElement("h3"), a=document.createElement("a"), p=document.createElement("p");cat.className="meta";cat.textContent=o.section;a.href=o.url;a.textContent=o.title;h.append(a);p.textContent=o.text;art.append(cat,h,p);results.append(art);}
  }catch{if(current===generation)status.textContent="Search is unavailable. Use the navigation to browse the site.";}
 }
 by("search-form").addEventListener("submit",e=>{e.preventDefault();const next=new URL(location.href);next.searchParams.set("q",field.value);history.replaceState({}, "",next);render(field.value);});
 const q=new URL(location.href).searchParams.get("q");if(q){field.value=q.slice(0,100);render(field.value);}
}
