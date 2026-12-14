const nav=document.querySelector('nav'),toggle=document.querySelector('.mobile-toggle');
if(toggle&&nav)toggle.addEventListener('click',()=>{const on=nav.classList.toggle('open');toggle.setAttribute('aria-expanded',String(on));toggle.textContent=on?'Close menu':'Menu'});
document.querySelectorAll('.drop').forEach(d=>d.addEventListener('toggle',()=>{if(d.open)document.querySelectorAll('.drop').forEach(o=>{if(o!==d)o.open=false})}));
document.addEventListener('click',e=>document.querySelectorAll('.drop').forEach(d=>{if(!d.contains(e.target))d.open=false}));
document.addEventListener('keydown',e=>{if(e.key==='Escape'){document.querySelectorAll('.drop').forEach(d=>d.open=false);if(nav?.classList.contains('open')){nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');toggle.textContent='Menu'}}});
const cards=[...document.querySelectorAll('.product-card')],filters=[...document.querySelectorAll('[data-filter]')],search=document.querySelector('#product-search');let active='all';
function apply(){let count=0;const q=(search?.value||'').trim().toLowerCase();cards.forEach(c=>{let visible=(active==='all'||c.dataset.category===active)&&(!q||c.textContent.toLowerCase().includes(q));c.hidden=!visible;if(visible)count++});const out=document.querySelector('#product-count');if(out)out.textContent=count+' product '+(count===1?'family':'families');document.querySelector('.empty')?.classList.toggle('visible',count===0)}
filters.forEach(f=>f.addEventListener('click',()=>{active=f.dataset.filter;filters.forEach(o=>{o.classList.toggle('active',f===o);o.setAttribute('aria-pressed',String(f===o))});apply()}));search?.addEventListener('input',apply);
const checks=[...document.querySelectorAll('.select-product input')],rfq=document.querySelector('#download-catalogue-rfq');
function selections(){return checks.filter(x=>x.checked).map(x=>x.value)}
function downloadText(name,text){const b=new Blob([text],{type:'text/plain;charset=utf-8'});const url=URL.createObjectURL(b);const a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)}
checks.forEach(x=>x.addEventListener('change',()=>{const selected=selections();document.querySelector('#selected-count').textContent=selected.length+' selected';rfq.disabled=selected.length===0}));
rfq?.addEventListener('click',()=>{const selected=selections();if(!selected.length)return;downloadText('GTG-product-request.txt','GLOBAL TRADE GATEWAY (PRIVATE) LIMITED — PRODUCT REQUEST\n\nProduct families:\n'+selected.map(s=>'- '+s).join('\n')+'\n\nCompany:\nContact:\nRequired configuration/model:\nQuantity:\nDestination:\nRequired delivery date:\nAdditional specifications:\n\nThis locally prepared request has not been submitted to GTG. Confirm approved contact details before sending.');document.querySelector('#catalogue-feedback').textContent='Your request file has been prepared locally. Nothing was submitted.'});
const form=document.querySelector('#brief-form');form?.addEventListener('submit',e=>{e.preventDefault();if(!form.reportValidity())return;let d=new FormData(form);let values=['Company: '+d.get('company'),'Contact person: '+d.get('name'),'Business email: '+d.get('email'),'Country: '+d.get('country'),'Requirement: '+d.get('requirement'),'Details: '+d.get('details')];downloadText('GTG-inquiry-brief.txt','GLOBAL TRADE GATEWAY (PRIVATE) LIMITED — COMMERCIAL INQUIRY\n\n'+values.join('\n\n')+'\n\nPrepared locally; not submitted or stored by GTG.');document.querySelector('#form-feedback').textContent='Your inquiry brief has been downloaded locally. No details were transmitted.'});

// Guided, deterministic solution planner (local only; no AI/backend claims).
const plannerForm=document.querySelector('#solution-planner');
let plannerBrief='';
const buyerMap={
 enterprise:{label:'Enterprise end user',focus:'Direct procurement, approved commercial options and enterprise rollout.'},
 datacentre:{label:'Data centre / cloud operator',focus:'Infrastructure architecture, capacity, compatibility and qualified deployment planning.'},
 reseller:{label:'Reseller / VAR / system integrator',focus:'Multi-brand channel sourcing, project BOM and commercial partner responsibilities.'},
 distributor:{label:'OEM / distributor',focus:'Product portfolio, territory, channel authorization and commercial collaboration.'},
 telecom:{label:'Telecom operator / ISP',focus:'Network infrastructure, connectivity, site planning and approved equipment requirements.'},
 institutional:{label:'Institutional end user',focus:'Direct procurement, documented requirements, rollout and asset lifecycle.'},
 finance:{label:'Banking / fintech technology buyer',focus:'Secure technology infrastructure, approved equipment procurement and qualified deployment scope.'}
};
const projectMap={
 hardware:{label:'Multi-brand hardware procurement',steps:['Document model/configuration, quantities and acceptable alternatives.','Validate qualified OEM/distributor sourcing, product availability and warranty scope.','Prepare a quotation for human commercial review.'],needs:['Detailed RFQ or Bill of Materials','Preferred OEM/model and technical specifications','Quantity, destination, lead time and warranty requirements']},
 datacentre:{label:'Data centre infrastructure',steps:['Confirm site, workloads, capacity, redundancy and approved project architecture with qualified resources.','Map compute, storage, networks, security, rack, power and cooling product requirements.','Coordinate sourcing, site readiness, delivery, integration and commissioning scope.'],needs:['Target site, capacity and workload requirements','Approved Bill of Materials and compatibility dependencies','Power, cooling, rack, networking, installation and commissioning requirements']},
 refresh:{label:'Technology refresh / lifecycle',steps:['Review existing asset inventory, target configuration and replacement priorities.','Confirm compatible equipment and rollout sequence.','Coordinate warranty, returned equipment, support and replacement arrangements.'],needs:['Existing inventory or model list','Target replacement configurations and quantities','Rollout timeline, support and return requirements']},
 serviceparts:{label:'Service parts / warranty / RMA',steps:['Confirm ownership, authorized service instructions, product/serial identity and warranty or return scope.','Validate approved disposition and appropriate commercial or service model without treating customer-owned stock as resale.','Coordinate approved replacement or return, condition evidence and service closure.'],needs:['Asset owner, service authorization, part numbers and serials','Warranty/RMA reference and agreed disposition','Collection or receiving sites, condition and approved timeline']},
 rollout:{label:'Enterprise multi-site deployment',steps:['Confirm approved BOM, installation scope, site access and schedule with qualified technical parties.','Map equipment by site/lot and agree receiving, asset handover and change-control requirements.','Coordinate milestone acceptance, documented exceptions and lifecycle support.'],needs:['Approved BOM, project sites and implementation responsibility','Site readiness, receiving window, floor/room, manpower and acceptance requirements','Asset identifiers, milestones and approved change/exception escalation']},
 channel:{label:'OEM / distributor channel opportunity',steps:['Identify product family, territory and target customer segment.','Confirm channel model, applicable authorization, warranty and commercial responsibilities.','Develop a structured business-development proposal for management review.'],needs:['Manufacturer or distributor name and product family','Target market, customer segment and proposed channel arrangement','Authorization scope, commercial terms and planned opportunity']}
};
function addPlannerSection(parent,heading,items){
 const section=document.createElement('section');section.className='planner-output-section';
 const h=document.createElement('h4');h.textContent=heading;section.appendChild(h);
 const ul=document.createElement('ul');items.forEach(item=>{const li=document.createElement('li');li.textContent=item;ul.appendChild(li)});section.appendChild(ul);parent.appendChild(section);
}
plannerForm?.addEventListener('submit',event=>{
 event.preventDefault();if(!plannerForm.reportValidity())return;
 const buyer=buyerMap[document.querySelector('#buyer-type').value],project=projectMap[document.querySelector('#project-type').value];if(!buyer||!project)return;
 const selected=[...plannerForm.querySelectorAll('.planner-options input:checked')].map(x=>x.value);
 const scope=document.querySelector('#delivery-scope').value,stage=document.querySelector('#project-stage').value,details=document.querySelector('#specifics').value.trim().slice(0,1000);
 const ownership=document.querySelector('#ownership-model').value,readiness=document.querySelector('#site-readiness').value;
 const ownershipMap={unknown:['Confirm whether the requirement is a sale, customer-owned service inventory or authorized return before commercial commitment.'],sale:['Verify product authenticity, channel, title transfer, invoice model, warranty and agreed commercial terms.'],customer:['Confirm asset owner, authorized service scope and permitted disposition; no resale or title transfer is implied.'],return:['Confirm warranty/RMA reference, asset identity, condition, approved return or repair and documented custody.']};
 const readinessMap={unknown:['Confirm site, receiving requirements and agreed deployment scope.'],standard:['Confirm approved recipient, handover location, receiving window and signed acceptance.'],inside:['Confirm floor/room, access, security, advance notice, handling manpower and receiving acceptance.'],technical:['Define installation, configuration, testing and commissioning responsibilities; verify qualified resources and milestone acceptance.']};
 const controls=[...ownershipMap[ownership],...readinessMap[readiness],'Record authorized changes, unresolved exceptions and approval before release or closure.'];
 const priorities=selected.length?selected:['Product priorities to be confirmed'];
 const supporting=scope.includes('International')||scope.includes('Multiple')?['Assess applicable trade compliance, product approvals and customs requirements.','Confirm the appropriate responsible entity, import/export representation and delivery scope.','Coordinate specialized logistics, warehousing and lifecycle support if required.']:['Confirm local delivery and agreed commercial responsibilities.','Coordinate international trade and import requirements if sourcing later involves cross-border movement.'];
 const result=document.querySelector('#planner-details');result.replaceChildren();
 document.querySelector('#planner-title').textContent=project.label;
 document.querySelector('#planner-summary').textContent=buyer.label+' — '+buyer.focus;
 addPlannerSection(result,'Selected technology priorities',priorities);
 addPlannerSection(result,'Recommended commercial next steps',project.steps);
 addPlannerSection(result,'Information required for review',project.needs);
 addPlannerSection(result,'Ownership, site readiness and approval controls',controls);
 addPlannerSection(result,'Supporting trade and lifecycle considerations',supporting);
 addPlannerSection(result,'Project context',[scope,stage,...(details?[details]:[])]);
 plannerBrief=['GLOBAL TRADE GATEWAY (PRIVATE) LIMITED — GUIDED TECHNOLOGY SOLUTION BRIEF','Buyer: '+buyer.label,'Requirement: '+project.label,'Delivery scope: '+scope,'Project stage: '+stage,'','Technology priorities:',...priorities.map(x=>'- '+x),'','Commercial next steps:',...project.steps.map(x=>'- '+x),'','Information required:',...project.needs.map(x=>'- '+x),'','Ownership, site readiness and approval controls:',...controls.map(x=>'- '+x),'','Supporting considerations:',...supporting.map(x=>'- '+x),'','Optional specifications: '+(details||'Not provided'),'','Rules-based preview only; not an AI-generated quote, availability or design. No information has been transmitted.'].join('\n');
 document.querySelector('#download-planner').disabled=false;document.querySelector('#planner-status').textContent='Your local brief is ready. No details have been submitted.';
});
document.querySelector('#download-planner')?.addEventListener('click',()=>{if(plannerBrief)downloadText('GTG-Technology-Solution-Brief.txt',plannerBrief)});
