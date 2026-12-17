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
if(by("search-form")){
 const field=by("q"), status=by("search-status"), results=by("search-results");
 const idx=fetch("/search-index.json").then(r=>{if(!r.ok)throw Error("index");return r.json();});idx.catch(()=>{});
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
