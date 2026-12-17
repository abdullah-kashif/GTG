# Buyer-initiated workflow labels reused in the homepage and RFQ.
journeys = {
 'upgrade': ('Infrastructure upgrade or new deployment','Describe the site, installed environment, required capacity and target date.','Existing environment and technical standards','Capacity, integration needs or rollout scope'),
 'bom': ('Approved BOM or tender specification','Add catalogue items or enter an exact model and part number for each line.','BOM, tender or project reference','Mandatory specifications and approved alternatives'),
 'replacement': ('Warranty replacement or spare','Share the failed item, exact part number or warranty reference if known.','Warranty, RMA or asset reference','Replacement reason and support requirement'),
 'deployment': ('Deployment or supply-chain support only','Equipment can already be purchased. Describe the physical scope and site handover.','Equipment location and destination','Staging, POC, RMA, trade or deployment responsibilities'),
}
quote_fields={
 'Rack server':'CPU and sockets · memory · drives and RAID · NICs · rails and power · support term',
 'Storage array':'Usable capacity · drive configuration · host protocol and ports · replication · installation and support',
 'Network switch':'Port count and speed · PoE · uplinks and optics · licence · stacking and warranty',
 'Wireless access point':'Coverage and quantity · radio and regulatory domain · controller compatibility · mounting and support',
 'Firewall appliance':'Sizing and interfaces · subscriptions and renewals · term · HA and support',
 'Business laptop':'Processor · RAM · SSD · display · OS image · docking and warranty',
 'Meeting-room video bar':'Room size · conferencing platform · controller · mounting and support',
 'IP phone':'Existing calling platform · licence or provisioning · power and accessories',
 'Receipt printer':'Interface · media and driver compatibility · deployment and warranty',
 'UPS':'Load and runtime · redundancy · input/output · installation and maintenance',
}
known_specs={
 'cisco-c9200l-24t':['24 data ports','4 × 1 GbE fixed uplinks','Network Essentials'],
 'cisco-c9200l-24p':['24 PoE+ ports','4 × 1 GbE fixed uplinks','Network Essentials'],
 'cisco-c9200l-48p':['48 PoE+ ports','4 × 1 GbE fixed uplinks','Network Essentials'],
 'dell-r760':['2U rack chassis','Two-socket platform'],
 'dell-r770':['2U rack chassis','Two-socket platform'],
 'hpe-dl380-gen12':['2U rack chassis','CPU, memory and storage depend on configuration'],
}
scm=(
 'technology-supply-chain','Technology Deployment & Supply Chain',
 'Coordinate equipment from supplier dispatch to site acceptance, even if your hardware is already purchased.','rack',
 [('POC, demonstration and returns','Scope inbound or return movement, asset handover, warranty exchanges and RMA records.'),
 ('Import/export and distribution','Define ship-from, destination, contracting party, IOR/EOR where applicable, customs coordination, warehousing, distribution and last-mile delivery.'),
 ('Staging, deployment and asset management','Agree receiving checks, serial and asset records, labelling, site scheduling, delivery, installation responsibilities and signed handover.')],
 ['Equipment list, origin and destination','Named site contacts, access windows and written responsibilities','Acceptance, trade and return requirements'],
 ['deployment','after-sales','international-fulfilment']
)
industry_solutions={
 'banking-fintech':['branch-customer-service','site-connectivity','security-uplift','data-centre-refresh'],
 'data-centres':['data-centre-refresh','hybrid-infrastructure','refresh-lifecycle','multi-site-deployment'],
 'telecom-isps':['site-connectivity','security-uplift','multi-site-deployment'],
 'healthcare':['workplace-rollout','site-connectivity','branch-customer-service'],
 'textiles-manufacturing':['warehouse-digitisation','site-connectivity','workplace-rollout'],
}
solution_others={
 'refresh-lifecycle':['data-centre-refresh','workplace-rollout'],
 'multi-site-deployment':['site-connectivity','workplace-rollout','data-centre-refresh'],
 'field-mobility':['workplace-rollout'],
 'industrial-edge':['warehouse-digitisation','site-connectivity'],
}
