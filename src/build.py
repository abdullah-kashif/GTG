#!/usr/bin/env python3
import json
from shutil import copyfile
from html import escape as E, unescape as U
from urllib.parse import urlencode
from pathlib import Path
from brands import brands, brand_groups, brand_labels, brand_aliases
from content import products, solutions, industries, services, resources, faqs
from catalog_expansion import extra_products, extra_solutions, expertise, secondary, corporate
from buyer_journeys import journeys, quote_fields, known_specs, scm, industry_solutions, solution_others
from rfq_content import pages as workflow_pages, expert_detail, updated_faqs
model_data=json.loads((Path(__file__).parent/'model_catalogue.json').read_text(encoding='utf-8'))
models=model_data['models']
server_profiles=json.loads((Path(__file__).parent/'server_profiles.json').read_text(encoding='utf-8'))
model_ids={m['id']:m for m in models}
services=[*services,scm]

# Premier technology verticals are the first three in every buyer discovery flow.
premier = [industries[2],industries[3],industries[4]]
priority_secondary = [industries[0],industries[1],*secondary]
industries = premier + priority_secondary
products = products + extra_products
solutions = solutions + extra_solutions

D=Path(__file__).resolve().parents[1]
phone='+92 335-2564806'
address='D-60, Lower Ground Floor, Block 4, Kehkashan, Clifton, Karachi – 75600, Pakistan.'
pdf='/GTG_Corporate_Profile_Test.pdf'
groups={
 'expertise':('Expertise','Start with the business outcome you need to achieve.',expertise),
 'products':('Products','Browse hardware by equipment family.',products),
 'solutions':('Solutions','Start with the project you need to scope.',solutions),
 'industries':('Industries','See relevant equipment and project examples by sector.',industries),
 'services':('Services & Support','Choose the sourcing, delivery or support services you need.',services),
 'resources':('Resources','Prepare your equipment list and delivery requirements.',resources),
 'company':('Company','Learn how Global Trade Gateway works.',corporate)
}
entries={r[0]:(g,r) for g,(_,_,rows) in groups.items() for r in rows}
extras={'source-deploy':'Source & Deploy','channel-sourcing':'Channel & Sourcing','technology-catalogue':'Technology Catalogue','request-a-quote':'Request a Quote','faq':'Frequently Asked Questions','contact':'Contact GTG','products':'All Products','about':'About GTG','privacy':'Test Site Privacy','search':'Search GTG','brands':'Brands by Enquiry','customer-stories':'Customer Stories','news-events':'News & Events','corporate-profile':'Corporate Profile','accessibility':'Accessibility','cookie-information':'Cookie Information','legal-information':'Legal Information & Preview Terms'}
def path(s):
 if not s: return '/'
 if s in model_ids: return '/models/'+s+'/'
 return '/'+(entries[s][0]+'/' if s in entries else '')+s+'/'
def title(k):
 if k in model_ids: return model_ids[k]['model']
 return U(entries[k][1][1]) if k in entries else extras.get(k,groups[k][0] if k in groups else k)
def pic(name,alt='',cls='',eager=False):
 return f'<img src="/assets/{name}.webp" alt="{E(alt)}" class="{cls}" {"fetchpriority=high" if eager else "loading=lazy"} decoding="async">'
def a(k,txt=None,cls=''):
 return f'<a class="{cls}" href="{path(k)}">{E(txt or title(k))}</a>'
def simple(link,txt,cls=''):
 return f'<a href="{E(link)}" class="{cls}">{E(txt)}</a>'
def btn(k,txt=None,alt=False):
 return a(k,txt,'btn alt' if alt else 'btn')
def quote(row=None,brand=None,journey=None,solution=None,model=None,txt=None,alt=False,configure=None):
 params={}
 if row: params['product']=row
 if brand: params['brand']=brand
 if journey: params['intent']=journey
 if solution: params['solution']=solution
 if model: params['reference']=model
 if configure: params['configure']=configure
 uri=path('request-a-quote')+('?'+urlencode(params) if params else '')
 return simple(uri,txt or ('Check Price & Availability' if brand else 'Request a Quote'),'btn alt' if alt else 'btn')
def show_brands_for(product):
 links=[simple(path('brands')+'#'+key, name, 'brand-chip') for key,(name,_,cats) in brands.items() if product in cats]
 if not links:return ''
 return f'<div class="brand-context"><h3>Manufacturer references</h3><div class="brand-links">{"".join(links)}</div><p>Availability and warranty are confirmed by quotation.</p></div>'
def brands_directory():
 return ''.join(f'<section class="wrap block catalogue-group">{section(heading)}<div class="cards brand-cards">'+''.join(
  f'<article class="card brand-card" id="{key}"><div class="card-body"><h3>{E(brands[key][0])}</h3><p>{E(brands[key][1])}</p><div class="brand-links">'+''.join(a(cat,brand_labels[cat],'brand-chip') for cat in brands[key][2])+f'</div>{(catalogue_link(brand=key,txt='Explore model references') if any(m['brand']==key for m in models) else '')}{quote(brand=brands[key][0])}</div></article>' for key in keys)+'</div></section>' for heading,keys in brand_groups)
def model_card(m,small=False):
 name=brands[m['brand']][0]
 tags=' '.join([m['model'],m.get('sku',''),m['type'],name,brand_aliases.get(m['brand'],'')])
 badge='Pakistan import reference' if m['evidence']=='sample' else 'OEM-listed option'
 signal=(f"<p class='model-evidence'>{m['declarations']} matched declarations · {m['importers']} importers</p>" if m['evidence']=='sample' else "<p class='model-evidence'>Not evidenced in the import sample</p>")
 sku=f"<p class='model-sku'>{E(m['sku'])}</p>" if m.get('sku') and m['sku'] not in m['model'] else ''
 if small:
  return f'<li>{a(m["id"],m["model"])} <span>{E(badge)}</span></li>'
 return f"""<article class="card model-card" data-model-card data-keywords="{E(tags)}" data-brand="{m['brand']}" data-kind="{E(m['type'])}" data-evidence="{m['evidence']}" data-solution="{m['solution']}"><div class="card-body"><p class="model-oem">{E(name)} · {E(m['type'])}</p><h3>{a(m['id'],m['model'])}</h3>{sku}<span class="evidence-chip {m['evidence']}">{E(badge)}</span>{signal}<div class="model-actions">{a(m['id'],'View reference','textlink')}<button type="button" class="btn alt" data-add-reference="{m['id']}" aria-label="Add {E(m['model'])} to RFQ">Add to RFQ</button></div></div></article>"""
def catalogue_link(brand=None,solution=None,kind=None,txt='Browse model references'):
 p={k:v for k,v in (('brand',brand),('solution',solution),('kind',kind)) if v}
 return simple(path('technology-catalogue')+('?' + urlencode(p) if p else ''),txt,'btn alt')
def reference_panel(k,g):
 if g=='products':
  matches=[m for m in models if m['category']==k]
 elif g=='solutions':
  matches=[m for m in models if m['solution'] in [k,*solution_others.get(k,[])]]
 elif g=='industries' and k in industry_solutions:
  return f'<section class="wrap block boundary-panel">{section("Start with your project requirement","Choose a solution to see relevant product families and model references. Exact equipment is confirmed after review.")}<div class="cards">{ref_cards(industry_solutions[k])}</div></section>'
 else:return ''
 if not matches:
  return f'<section class="wrap block boundary-panel">{section("Have a model or specification already?","Provide your BOM or equipment specification. The catalogue is a selected reference set, not the limit of what you can request.")}{quote(row=k if g=="products" else None,journey="bom",solution=k if g=="solutions" else None)}</section>'
 return f'<section class="wrap block boundary-panel">{section("OEM and model references","Use these references to scope an upgrade, refresh or exact-model enquiry. Supply and compatibility are verified at quotation.")}<div class="cards model-cards">{"".join(model_card(m) for m in matches[:6])}</div><div class="actions">{catalogue_link(solution=k if g=="solutions" and any(m["solution"]==k for m in matches) else None,txt="Explore the technology catalogue")}<a class="btn" href="/request-a-quote/">Open RFQ<span data-rfq-count></span></a></div></section>'
def section(h,desc=''):
 return f'<div class="section-head"><h2>{E(h)}</h2>'+ (f'<p>{E(desc)}</p>' if desc else '')+'</div>'
def image_for(name,cls='',eager=False):
 return pic(name,{'textile':'Illustrative textile dispatch facility','health':'Illustrative healthcare reception','rack':'Illustrative enterprise data-centre aisle','work':'Illustrative equipment staging area','enterprise-hardware':'Illustrative enterprise server hardware'}.get(name,''),cls,eager)

menus={
'products':[('Infrastructure',['servers-storage','networking-security','telecom-edge','optics-cabling','racks-power-cooling']),('Workplace & operations',['business-endpoints','workplace-collaboration','communications-voice','printing-capture','retail-frontline']),('Specialist & lifecycle',['physical-security','spares-components','software-entitlements','specialist-banking-devices','technology-catalogue','brands'])],
'expertise':[('Infrastructure & resilience',['digital-infrastructure','security-resilience']),('People & operations',['employee-digital-workplace','customer-facing-technology','operations-digitisation'])],
'solutions':[('Infrastructure & protection',['data-centre-refresh','site-connectivity','hybrid-infrastructure','security-uplift']),('Workplace & customer operations',['workplace-rollout','branch-customer-service','field-mobility','warehouse-digitisation','industrial-edge']),('Programme delivery',['multi-site-deployment','refresh-lifecycle'])],
'industries':[('Premier: Technology & Financial Services',['data-centres','banking-fintech','telecom-isps']),('Secondary: Healthcare & manufacturing',['textiles-manufacturing','healthcare','pharma-life-sciences','agriculture-food-fmcg','electronics-industrial']),('Secondary: Other enterprise sectors',['retail-distribution','transport-logistics','education-research','public-institutions','energy-utilities'])],
'services':[('Source & deploy',['source-deploy','request-a-quote','sourcing-quotation','deployment']),('Lifecycle & international',['after-sales','technology-supply-chain','international-fulfilment'])],
'resources':[('Planning guides',['rfq-checklist','site-readiness','faq']),('Updates & examples',['customer-stories','project-examples','news-events','PROFILE'])],
'about':[('Company',['about','history-vision','international-presence','corporate-profile']),('Channel & sourcing',['channel-sourcing','channel-partners','supplier-standards','contact'])]
}
menus={k:menus[k] for k in ('solutions','industries','products','expertise','services','resources','about')}
menulabel={'products':'Products','expertise':'Expertise','solutions':'Solutions','industries':'Industries','services':'Services & Support','resources':'Resources','about':'About'}
def navlink(k):
 return simple(pdf,'Corporate Profile (PDF)') if k=='PROFILE' else a(k)
def header():
 menu=''
 for k,lanes in menus.items():
  cols=''.join('<div><p class="mega-group">'+E(lane)+'</p>'+''.join(navlink(i) for i in items)+'</div>' for lane,items in lanes)
  lead=(groups[k][1] if k in groups else 'Learn how Global Trade Gateway sources and supports multi-brand enterprise hardware.')
  menu+=f'''<div class="nav-group"><button class="nav-toggle" type="button" aria-expanded="false" aria-controls="menu-{k}">{menulabel[k]}<span class="chevron" aria-hidden="true"></span></button><div class="mega" id="menu-{k}" hidden><div class="mega-content lanes-{len(lanes)}"><div class="mega-intro"><p>{E(lead)}</p>{a(k,'Explore '+menulabel[k],'textlink')}</div>{cols}</div></div></div>'''
 return f'''<a class="skip" href="#main">Skip to content</a><header class="mast"><div class="utility"><div class="wrap"><span>Private management preview</span><div>{a('customer-stories')}{a('news-events')}{a('contact','Contact')}{a('search','Search')}</div></div></div><div class="nav-shell"><div class="wrap mast-in"><a class="logo" href="/"><img src="/assets/gtg-logo.webp" alt="Global Trade Gateway" width="117" height="53"></a><button class="mobile-toggle" type="button" id="nav-toggle" aria-expanded="false" aria-controls="primary-nav">Menu</button><nav class="mega-nav" id="primary-nav" aria-label="Main navigation">{menu}</nav>{btn('request-a-quote')}</div></div></header>'''
def footer():
 columns={
  'Expertise':['digital-infrastructure','employee-digital-workplace','customer-facing-technology','operations-digitisation','security-resilience'],
  'Products & Solutions':['products','technology-catalogue','brands','solutions','servers-storage','networking-security','workplace-collaboration','warehouse-digitisation'],
  'Industries':['industries','data-centres','banking-fintech','telecom-isps','textiles-manufacturing','healthcare'],
  'Services':['source-deploy','sourcing-quotation','deployment','after-sales','technology-supply-chain','international-fulfilment'],
  'Resources':['customer-stories','news-events','rfq-checklist','site-readiness','faq','PROFILE'],
  'About GTG':['about','history-vision','international-presence','channel-sourcing','channel-partners','supplier-standards','contact']
 }
 nav=''.join(f'<div><h3>{E(k)}</h3>'+''.join(navlink(i) for i in vals)+'</div>' for k,vals in columns.items())
 return f'''<footer><div class="wrap"><div class="footer-top"><div><p class="foot-brand">Global Trade Gateway</p><p>{address}</p><a href="tel:+923352564806">{phone}</a></div>{simple(path("request-a-quote"),"Request a Quote","btn light")}</div><nav aria-label="Footer navigation" class="footer-links">{nav}</nav><div class="footer-bottom"><span>© 2026 Global Trade Gateway</span>{a('privacy','Privacy')}{a('cookie-information')}{a('legal-information')}{a('accessibility')}<a href="#top">Back to top</a></div></div></footer>'''
def doc(t,desc,body):
 scripts='<script src="/server-rules.js" defer></script><script src="/server-builder.js" defer></script>' if 'id="server-config"' in body else ''
 page_title=t if t.endswith('GTG') else t+' | GTG'
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="description" content="{E(desc)}"><meta name="theme-color" content="#fcfaf7"><title>{E(page_title)}</title><link rel="stylesheet" href="/style.css"><script src="/app.js" defer></script><script src="/project-rfq.js" defer></script>{scripts}</head><body id="top">{header()}<main id="main">{body}</main>{footer()}</body></html>'''
def write(k,t,d,b):
 p=D/path(k).strip('/')/'index.html';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(doc(t,d,b),encoding='utf-8')
def crumbs(k=None,g=None):
 return '<nav class="breadcrumb wrap" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span>'+(a(g)+'<span aria-hidden="true">/</span>' if g else '')+f'<span aria-current="page">{E(title(k))}</span></nav>'
def lead(k,t,desc,img=None,g=None,cta=False):
 return crumbs(k,g)+f'<section class="wrap page-hero'+(' with-image' if img else '')+f'"><div><h1>{E(t)}</h1><p class="lead">{E(desc)}</p>'+ (f'<div class="actions">{quote(k if g=="products" else None,journey='upgrade' if g=='solutions' else None,solution=k if g=='solutions' else None)}</div>' if cta else '')+'</div>'+ (image_for(img,'lede-img',True) if img else '')+'</section>'
def card(row,image=False):
 k,t,d,img,*_=row
 return f'<article class="card">'+(image_for(img,'card-img') if image else '')+f'<div class="card-body"><h3>{a(k,t)}</h3><p>{E(d)}</p>{a(k,"Explore "+(t if len(t)<31 else "this category"),"textlink")}</div></article>'
def ref_cards(ks):
 return ''.join(card(entries[k][1]) if k in entries else f'<article class="card"><div class="card-body"><h3>{a(k)}</h3>{a(k,"Open page","textlink")}</div></article>' for k in ks)
def grouped(heading,desc,rows,anchor='',images=False):
 return f'<section class="wrap block catalogue-group" id="{E(anchor)}">{section(heading,desc)}<div class="cards">'+''.join(card(r,images) for r in rows)+'</div></section>'
def lookup(slugs):
 return [entries[k][1] for k in slugs]
def band(t,d,cta='Request a Quote',k='request-a-quote'):
 return f'<section class="cta-band"><div class="wrap"><div><h2>{E(t)}</h2><p>{E(d)}</p></div>{btn(k,cta)}</div></section>'

home=f'''
<section class="hero wrap"><div class="hero-copy"><p class="eyebrow">Global Multi-Brand Technology Reseller</p><h1>Enterprise technology.<br><span>Built around your project.</span></h1><p class="lead">Start with your infrastructure requirement. Global Trade Gateway sources multi-brand enterprise hardware and coordinates deployment, warranty replacements and supply-chain support under a defined scope.</p><div class="actions">{btn('solutions','Explore Solutions')}{btn('request-a-quote','Start a Project RFQ',True)}</div></div><figure class="hero-photo">{image_for('enterprise-hardware','',True)}</figure></section>
<section class="route-band"><div class="wrap route-grid project-paths">
{''.join(f'<div><h2>{E(label)}</h2><p>{E(copy)}</p>{simple(path("request-a-quote")+"?intent="+key,"Start this RFQ","textlink")}</div>' for key,(label,copy,_,_) in journeys.items())}
</div></section>
{grouped('Solutions for enterprise infrastructure','Start with the work you need done. Identify the product families and manufacturer options after the project scope is clear.',lookup(['data-centre-refresh','site-connectivity','workplace-rollout']),'featured-solutions',True)}
<section class="wrap block" id="products">{section('Enterprise hardware','Compare equipment by family, configuration and availability—not by a single OEM catalogue.')}<div class="cards">{''.join(card(r) for r in lookup(['servers-storage','networking-security','workplace-collaboration','business-endpoints','printing-capture','spares-components']))}</div><div class="actions">{btn('technology-catalogue','Explore OEMs and Models',True)}{btn('products','Browse Product Families',True)}</div></section>
<section class="market" id="industries"><div class="wrap block">{section('Technology & Financial Services','GTG’s premier industry group for reselling and deployment.')}<div class="cards market-cards">{''.join(card(r,True) for r in premier)}</div><div class="actions">{simple('/industries/#secondary','Explore Secondary Industries','btn alt')}{btn('industries','View All Industries',True)}</div></div></section>
{grouped('Secondary reselling markets','Start with a repeatable equipment requirement at a factory, healthcare site, warehouse or office.',lookup(['textiles-manufacturing','healthcare','pharma-life-sciences']),'secondary-industries',True)}
{grouped('Business expertise','Start with an outcome, then explore the equipment and project scope.',expertise,'business-expertise')}
<section class="wrap block" id="deployment"><div class="feature">{image_for('work','feature-img')}<div><h2>From the equipment list to site handover</h2><p>Buy hardware only, or add staging, asset records, installation coordination and handover. Agree warranty and returns before you order.</p><ul class="feature-list"><li>{a('sourcing-quotation')}</li><li>{a('deployment')}</li><li>{a('after-sales')}</li><li>{a('technology-supply-chain')}</li></ul>{btn('services','Explore Services',True)}</div></div></section>
<section class="resource-strip"><div class="wrap block">{section('Guides, stories & updates','Use the project examples to scope a buying requirement, or see the latest management-preview changes.')}<div class="cards">{''.join(card(r) for r in resources)}</div><div class="actions">{btn('customer-stories','Customer Stories',True)}{btn('news-events','News & Events',True)}</div></div></section>
<section class="wrap block ancillary" id="about"><div><h2>About GTG</h2><p>A Pakistan-based multi-brand technology reseller for enterprises, integrators, resellers and international project teams.</p>{a('about','Learn About GTG','textlink')}</div><div id="fulfilment"><h2>International technology fulfilment</h2><p>Where equipment crosses borders, add agreed trade coordination, freight, customs, delivery or IOR/EOR arrangements.</p>{a('international-fulfilment','Explore International Fulfilment','textlink')}</div></section>
<div id="quote">{band('What do you need to buy or deploy?','Send your part numbers, equipment list or site requirement.')}</div>'''
write('', 'Enterprise Technology, Globally Sourced','GTG supplies multi-brand enterprise hardware and agreed deployment support.',home)
for g,(name,d,rows) in groups.items():
 feature={'products':'rack','expertise':'work','solutions':'work','industries':'rack','services':'work','resources':None,'company':'work'}[g]
 b=lead(g,name,d,feature)
 if g=='products':
  b+=f'<section class="wrap brand-overview"><div><h2>Looking for a particular manufacturer?</h2><p>Start with a brand name or submit an exact model for quotation.</p></div>{btn("technology-catalogue","Browse OEMs and Models",True)}</section>'
 if g=='industries':
  b+=grouped('Premier: Technology & Financial Services','GTG’s first sector group for enterprise hardware resale and infrastructure projects.',premier,'premier',True)
  b+=grouped('Secondary: Sector reselling programmes','Pakistan industry database segments, grouped around GTG equipment and deployment use cases. These are target markets, not claims of completed customer engagements.',priority_secondary,'secondary')
 elif g in ('products','solutions'):
  for lane,items in menus[g]:
   b+=grouped(lane,'',lookup([k for k in items if k in entries]),lane.lower().split(' ')[0])
 else:
  b+=f'<section class="wrap block grid-start" aria-label="{name}"><div class="cards">'+''.join(card(r) for r in rows)+'</div></section>'
 if g=='services': b+=f'<div class="wrap actions">{btn("source-deploy","Open Source & Deploy",True)}</div>'
 if g=='resources': b+=f'<section class="wrap block extra-links"><h2>More resources</h2>{a("customer-stories",cls="textlink")}{a("news-events",cls="textlink")}{a("faq",cls="textlink")}{simple(pdf,"Corporate Profile (PDF)","textlink")}</section>'
 write(g,name,d,b+band('Start with your requirement','Share the equipment list, delivery site or project scope.'))
for k,(g,row) in entries.items():
 _,t,d,img,sections,inputs,related=row
 items=''.join(f'<article class="scope-item"><h3>{E(st)}</h3><p>{E(sd)}</p></article>' for st,sd in sections)
 checks=''.join(f'<li>{E(s)}</li>' for s in inputs)
 b=lead(k,t,d,img,g,g not in ('resources','company'))+f'<section class="wrap block details"><div><h2>{("What to consider" if g in ('resources','company') else "What you can request")}</h2>{items}</div><aside><h2>Before requesting a quote</h2><ul>{checks}</ul>{quote(k if g=="products" else None)}{show_brands_for(k) if g=="products" else ""}</aside></section><section class="resource-strip"><div class="wrap block">{section("Related pages")}<div class="cards">{ref_cards(related)}</div></div></section>'
 if k in expert_detail:
  eh, es, sol=expert_detail[k]
  b+=f'<section class="wrap block workflow"><h2>{E(eh)}</h2><div class="workflow-grid">'+''.join(f'<article><h3>{E(h)}</h3><p>{E(p)}</p></article>' for h,p in es)+f'</div><div class="actions">{btn(sol,alt=True)}{quote(journey="upgrade",solution=sol,txt="Scope this project")}</div></section>'
 if k not in workflow_pages: write(k,t,d,b+reference_panel(k,g))
for k,(t,d,blocks,related) in workflow_pages.items():
 g=entries[k][0] if k in entries else ('services' if k=='source-deploy' else 'company')
 picname='rack' if k in ('source-deploy','deployment','site-readiness') else 'work' if k in ('sourcing-quotation','rfq-checklist') else None
 body=lead(k,t,d,picname,g)
 if k in ('source-deploy','sourcing-quotation','deployment','rfq-checklist','site-readiness'):
  primary=quote(journey='deployment' if k in ('deployment','site-readiness') else 'upgrade' if k in ('source-deploy','rfq-checklist') else 'bom',txt='Scope deployment' if k in ('deployment','site-readiness') else 'Build a project RFQ')
  secondary=catalogue_link(txt='Find an OEM model or part number')
 else:
  primary=btn('contact','Contact GTG');secondary=btn('supplier-standards' if k!='supplier-standards' else 'channel-partners',alt=True)
 body+=f'<div class="wrap actions workflow-actions">{primary}{secondary}</div>'
 for heading,parts in blocks:
  body+=f'<section class="wrap block workflow"><h2>{E(heading)}</h2><div class="workflow-grid">'+''.join(f'<article><h3>{E(h)}</h3><p>{E(p)}</p></article>' for h,p in parts)+'</div></section>'
 body+='<section class="wrap block extra-links"><h2>Next steps</h2>'+''.join(a(x,y,'textlink') for x,y in related)+'</section>'
 write(k,t,d,body)
about=lead('about','About Global Trade Gateway','We help buyers source and deploy multi-brand enterprise hardware against a defined commercial and technical requirement.','work')+f'''
<section class="wrap block cluster"><article><h2>Our approach</h2><p>GTG serves enterprises, resellers, integrators and international project teams. We start with the buyer’s requirement, confirm the hardware configuration and sourcing route, then quote supply and agreed deployment separately.</p></article><article><h2>Our vision</h2><p>To become a trusted international multi-brand technology reseller known for dependable sourcing and accountable delivery.</p></article><article><h2>Our mission</h2><p>Help businesses buy and deploy suitable IT hardware through qualified sourcing, clear commercial terms and support matched to their project.</p></article><article><h2>Corporate profile</h2><p>Review GTG’s equipment portfolio, sectors and delivery approach in our test edition corporate profile.</p>{a('corporate-profile',cls='textlink')}</article></section><section class="wrap block extra-links"><h2>Explore GTG</h2>{a('history-vision',cls='textlink')}{a('international-presence',cls='textlink')}{a('channel-partners',cls='textlink')}{a('supplier-standards',cls='textlink')}</section>'''+band('Talk to GTG','Speak to us about a defined requirement.', 'Contact GTG','contact')
write('about','About GTG','Learn about Global Trade Gateway and its enterprise reselling model.',about)
contact=lead('contact','Contact GTG','Speak to us about a hardware quote, an installation site or a support requirement.')+f'''<section class="wrap block cluster"><article><h2>Equipment, deployment or warranty</h2><p>Have your equipment list, project site or existing GTG request code ready. This test site does not submit enquiries.</p><p><a href="tel:+923352564806">{phone}</a></p>{btn('request-a-quote','Prepare a Test RFQ')}</article><article><h2>Channel and supplier enquiries</h2><p>Prepare your legal company name, market and product coverage, or the scope of a specific channel opportunity.</p>{a('channel-sourcing','Review the sourcing routes','textlink')}<h3>Head office</h3><p>{address}</p></article></section>'''
write('contact','Contact GTG','GTG business enquiries and head-office information.',contact)
faq=lead('faq','Frequently asked questions','Answers on equipment sourcing, pricing and project scope.')+f'<section class="wrap block faq-list">'+''.join(f'<details><summary>{E(q)}</summary><p>{E(ans)}</p></details>' for q,ans in updated_faqs)+'</section>'+band('Need a quote for a specific configuration?','Prepare an equipment request to review.')
write('faq','Frequently Asked Questions','Answers on GTG hardware enquiries, warranty and deployment.',faq)
privacy=lead('privacy','Privacy & test data','This private website is intended for management review.')+'''<section class="wrap block cluster"><article><h2>RFQ draft data</h2><p>The RFQ generator prepares a draft in the browser. GTG does not receive or store the form fields through this test page. Only selected public catalogue reference IDs are saved temporarily in the browser tab to build the item list. Use sample information and do not enter confidential or client data.</p></article><article><h2>Access & downloads</h2><p>Access is controlled by the hosting platform. Copies and downloads are saved only when you choose the related action in your browser.</p></article></section>'''
write('privacy','Privacy & Test Data','How the private GTG test website handles draft data.',privacy)
brand_intro=lead('brands','Brands by Enquiry','Know the manufacturer or product family? Use it to prepare a sourcing request, or include an exact model or part number.')
brand_intro+=f'<div class="wrap actions">{catalogue_link(txt="Compare product and model references")}</div>'
brand_intro+='<div class="wrap"><p class="note brand-note"><strong>Sourcing references, not a stock list.</strong> Brand names identify the equipment buyers may enquire about. A listing does not imply an OEM partnership or distributor appointment. GTG checks the supply route, product condition, lead time and warranty for each quotation.</p></div>'
write('brands','Brands by Enquiry','Browse manufacturer references for quote-led enterprise hardware sourcing.',brand_intro+brands_directory()+band('Need a different brand or an exact part number?','Enter any manufacturer name and specify whether alternatives are acceptable.'))
opts=''.join(f'<option value="{k}">{E(t)}</option>' for k,t,*_ in products)
brands_sorted=sorted(brands.items(), key=lambda item: item[1][0].casefold())
brand_opts=''.join(f'<option value="{E(record[0])}"></option>' for _,record in brands_sorted)
brand_picker_opts=''.join(
 f'<option value="{E(name)}" data-match="{E(name+" "+brand_aliases.get(key,""))}">{E(name)}</option>'
 for key,(name,description,categories) in brands_sorted
)
from rfq_markup import project_form
rfq=lead('request-a-quote','Build a project RFQ','Start with a server part number and capacity target, or describe a procurement, upgrade or deployment project.')
rfq+=project_form(journeys,opts,brand_opts)
write('request-a-quote','Request a Quote','Prepare a demand-led, multi-item project enquiry for private testing.',rfq)

select_options=lambda options: ''.join(f'<option value="{E(v)}">{E(label)}</option>' for v,label in options)
catalogue=lead('technology-catalogue','Technology catalogue','Browse OEMs and model references to support an upgrade, approved BOM or replacement. Start with your project if the model is not yet decided.')
catalogue+=f"""<section class="wrap block catalogue-body">
<div class="source-note"><strong>Evidence key</strong><p><b>Pakistan import reference:</b> identified in selected equipment descriptions from the July 2024–June 2025 sample. <b>OEM-listed option:</b> checked against manufacturer documentation, not shown here as a Pakistan import. Counts are matched declarations, not units, orders or market share. Nothing here implies stock, an appointment or direct equivalence.</p></div>
<div class="catalog-toolbar"><label>Search OEM, model or part number<input id="catalog-query" type="search" placeholder="For example, R760, Cisco or EliteBook" aria-controls="catalog-models"></label><label>OEM<select id="catalog-brand"><option value="">All OEMs</option>{select_options(sorted({(m['brand'],brands[m['brand']][0]) for m in models},key=lambda x:x[1]))}</select></label><label>Equipment type<select id="catalog-kind"><option value="">All equipment types</option>{select_options([(t,t) for t in sorted({m['type'] for m in models})])}</select></label><label>Evidence<select id="catalog-evidence"><option value="">All evidence types</option><option value="sample">Pakistan import reference</option><option value="oem">OEM-listed option</option></select></label><label>Solution<select id="catalog-solution"><option value="">All solutions</option>{select_options(sorted({(m['solution'],title(m['solution'])) for m in models},key=lambda x:x[1]))}</select></label><button class="btn alt" type="button" id="catalog-reset">Clear filters</button></div>
<div class="catalog-counter"><p id="catalog-count" role="status">{len(models)} model references</p><div class="catalog-quick"><a class="textlink" href="/request-a-quote/?intent=bom">Open RFQ<span data-rfq-count></span></a><a class="textlink" href="/request-a-quote/?intent=bom#bulk-entry">Paste Part Numbers</a></div></div>
<div class="cards model-cards" id="catalog-models">{''.join(model_card(m) for m in models)}</div>
<p class="field-help" id="catalog-no-match" hidden>No matching references. Clear filters or request a quote from your specification.</p></section>"""
featured_servers="<section class='wrap block workflow'><h2>Configure a server BOM</h2><p>Selected OEM profiles connect chassis, processor, memory, storage and dependent equipment.</p><div class='actions'>"+''.join(simple('/request-a-quote/?'+urlencode({'server':p['base']})+'#server-config',p['model'],'btn alt') for p in server_profiles['profiles'])+"</div></section>"
catalogue=catalogue.replace('<section class="wrap block catalogue-body">',featured_servers+'<section class="wrap block catalogue-body">',1)
write('technology-catalogue','Technology Catalogue','Search GTG equipment by OEM, solution, model or part number.',catalogue)
for m in models:
 k=m['id']; b=brands[m['brand']][0]
 st='Pakistan import reference' if m['evidence']=='sample' else 'OEM-listed option'
 note=(f"The historical sample contains {m['declarations']} matching declaration(s) across {m['importers']} importer(s). This is a description match, not stock, units, sales or GTG authorization." if m['evidence']=='sample' else "This option is supported by manufacturer documentation. No Pakistan import observation, local availability or direct compatibility with an installed model is established here.")
 sourced_spec=''.join(f'<li>{E(x)}</li>' for x in known_specs.get(k,[]))
 spec_panel=f'<h3>Manufacturer reference details</h3><ul>{sourced_spec}</ul>' if sourced_spec else ''
 ref=simple(m['url'],'Read OEM documentation','textlink') if m['url'] else ''
 sku=f'<p><strong>Part number:</strong> {E(m["sku"])}</p>' if m['sku'] else ''
 body=lead(k,m['model'],f"{b} · {m['type']}. Request a review for your approved configuration, location and warranty needs.",None,'technology-catalogue')
 body+=f"""<section class="wrap block details"><div><h2>{E(st)}</h2><p>{E(note)}</p>{sku}{spec_panel}{ref}<h3 class="model-quote-heading">Details to provide for quotation</h3><p>{E(quote_fields[m['type']])}</p><p>Confirm the exact OEM part number, entitlement, support territory and lifecycle before ordering.</p><div class="actions"><button class="btn alt" type="button" data-add-reference="{k}">Add to RFQ</button>{quote(journey='bom',model=k,txt='Quote This Model')}{quote(journey='upgrade',model=k,txt='Configure an Upgrade',alt=True,configure='installed')}</div></div><aside><h2>Find related options</h2>{a(m['solution'],cls='textlink')}<p>{a(m['category'],cls='textlink')}</p>{catalogue_link(brand=m['brand'],txt='Compare this manufacturer')}</aside></section>"""
 if k=='hpe-dl380-gen11':
  body+=f'<section class="wrap block workflow"><h2>Configure the 8SFF CTO chassis</h2><p>Confirm exact SKU P52534-B21. Other factory configurations must be reviewed separately.</p>{simple("/request-a-quote/?server=P52534-B21#server-config","Build server BOM","btn")}</section>'
 write(k,m['model'],f"{b} {m['model']} equipment reference and RFQ configuration fields.",body)

search=lead('search','Search GTG','Find a product family, industry, service or planning guide.')+'''<section class="wrap block search-page"><form id="search-form" role="search"><label for="q">Search the site</label><div><input type="search" id="q" name="q" maxlength="100" placeholder="Try storage, textile, or warranty"><button class="btn" type="submit">Search</button></div></form><p id="search-status" role="status">Search by a product, industry or service.</p><div id="search-results"></div><noscript><p>Enable JavaScript for search, or use the main navigation.</p></noscript></section>'''
write('search','Search GTG','Search the GTG private preview.',search)
stories=lead('customer-stories','Customer Stories','Explore illustrative equipment scoping for customer projects.')+f"""<section class="wrap block cluster"><article><h2>Approved client stories</h2><p>No named client cases are published in this private preview. Client references and outcomes will be added only when verified and approved for release.</p></article><article><h2>Project scenarios</h2><p>See how a textile dispatch station, healthcare administration rollout or enterprise equipment refresh could be packaged. These are planning examples, not completed engagements.</p>{a("project-examples",cls="textlink")}</article></section>"""
write('customer-stories','Customer Stories','Illustrative projects and the status of approved GTG client stories.',stories)
news=lead('news-events','News & Events','GTG announcements and events for management review.')+f"""<section class="wrap block cluster"><article><h2>Website preview update</h2><p>The website preview now separates GTG’s business expertise, customer solutions, product categories and industry priorities.</p>{a('products','View the updated catalogue','textlink')}</article><article><h2>Upcoming events</h2><p>No GTG events have been announced in this preview.</p>{a('contact','Contact GTG','textlink')}</article></section>"""
write('news-events','News & Events','GTG management-preview updates and event information.',news)
profile=lead('corporate-profile','Corporate Profile','Read GTG’s management-review profile on multi-brand hardware and deployment.')+f'<section class="wrap block"><p>The linked PDF is the existing test edition. The latest industry and catalogue detail is maintained on the website.</p><div class="actions">{simple(pdf,"View Corporate Profile (PDF)","btn")}{btn("products","View Current Catalogue",True)}</div></section>'
write('corporate-profile','Corporate Profile','GTG corporate profile test PDF and current catalogue links.',profile)
legal_pages={
'accessibility':('Accessibility','The private preview supports keyboard navigation, visible focus and text resizing. No formal accessibility conformance claim is made.','If a menu, page or form is difficult to use, report the page address and what happened to GTG.'),
'cookie-information':('Cookie Information','The GTG preview does not add analytics or advertising cookies. The hosting platform may use cookies for sign-in and access.','Use your browser settings or the hosting platform controls to manage cookies. GTG does not provide a separate consent panel for this preview.'),
'legal-information':('Legal Information & Preview Terms','This private management preview is for review. Product descriptions are not price lists, stock confirmations, offers or authorization statements.','For an actual order, rely on the confirmed quotation and contract. Supply, warranty, service and delivery responsibilities are agreed per order.')}
for k,(t,d,b) in legal_pages.items():
 write(k,t,d,lead(k,t,d)+f'<section class="wrap block"><p>{E(b)}</p><p class="policy-contact">{a("contact","Contact GTG","textlink")}</p></section>')
index=[{'title':'Technology Catalogue','section':'Products','url':path('technology-catalogue'),'text':'Search OEMs, models, SKU references and solutions.','terms':'rack network banking data centre workplace part number'}, {'title':'Brands by Enquiry','section':'Products','url':'/brands/','text':'Check price and availability by manufacturer and product family.','terms':' '.join(name+' '+desc for name,desc,_ in brands.values())}]
for k,(group,row) in entries.items():
 _,t,d,_,sections,checks,_=row
 index.append({'title':U(t),'section':groups[group][0],'url':path(k),'text':d,'terms':' '.join([U(str(item)) for item in sections]+checks)})
for k in [*groups,'source-deploy','channel-sourcing','about','contact','faq','request-a-quote','privacy','customer-stories','news-events','corporate-profile','accessibility','cookie-information','legal-information']:
 index.append({'title':title(k),'section':'Overview','url':path(k),'text':groups[k][1] if k in groups else 'GTG '+title(k),'terms':''})
for m in models:
 b=brands[m['brand']][0]
 index.append({'title':m['model'],'section':b,'url':path(m['id']),'text':m['type']+' · '+('Pakistan import reference' if m['evidence']=='sample' else 'OEM-listed option'),'terms':' '.join([m['sku'],b,brand_aliases.get(m['brand'],''),m['type'],title(m['solution'])])})
copyfile(Path(__file__).parent/'server_profiles.json',D/'server-profiles.json')
(D/'rfq-models.json').write_text(json.dumps({m['id']:{'brand':brands[m['brand']][0],'model':m['model'],'type':m['type'],'sku':m['sku'],'category':title(m['category']),'specs':known_specs.get(m['id'],[])} for m in models},ensure_ascii=False),encoding='utf-8')
(D/'search-index.json').write_text(json.dumps(index,ensure_ascii=False),encoding='utf-8')
