# Customer-facing GTG workflow copy. These are requirements and quotation gates, not service guarantees.
pages = {
 'source-deploy': (
  'Source & Deploy',
  'Move from an installed asset or new equipment requirement to a quotable configuration, agreed delivery scope and documented site handover.',
  [('Choose the right route', [
   ('Upgrade installed hardware','Identify the existing make, model, populated components and firmware. Add the target state and separate BOM lines for only what changes.'),
   ('Buy against an approved BOM','Use the exact OEM part numbers and quantities. Identify mandatory lines, permitted alternates and items that must arrive together.'),
   ('Deploy customer-owned equipment','Provide ship-from location, destination, equipment count and the receiving, staging, installation and testing you want scoped.')]),
   ('Agree what the order covers',[
   ('Equipment and sourcing','Exact configuration, condition, lead time, warranty territory and documented approval of any substitution.'),
   ('Delivery and site work','Named handoff points, delivery windows, rack-and-stack or configuration ownership, and the evidence required for acceptance.'),
   ('Cross-border and after-sales options','Where required, quote trade, customs, IOR/EOR, final delivery or RMA support under an agreed statement of work.')])],
  [('request-a-quote','Build a project RFQ'),('sourcing-quotation','Multi-brand sourcing'),('deployment','Deployment & handover'),('site-readiness','Check site readiness')]),
 'sourcing-quotation': (
  'Multi-Brand Sourcing & Quotation',
  'Quote the whole project or just the hardware. Keep the installed platform, requested configuration and approved alternatives distinct.',
  [('From request to commercial quote',[
   ('Line-level intake','Capture the GTG request code, your tender reference, exact SKUs if known, quantities, site, date and whether equivalents are allowed. Flag must-match components.'),
   ('Configuration review','Check compatibility and omissions: supported processor and memory combinations, drive bays and backplanes, host or network interfaces, power, rails, licences and support. Obtain technical or OEM confirmation where needed.'),
   ('Comparable offers','Compare supply route, condition, included accessories, warranty and support territory, lead time, price validity, applicable delivery terms and documented exclusions.'),
   ('Approval before order','Keep the requested item on record. List any proposed alternative separately with its technical and commercial differences; get written buyer approval before substitution.')]),
   ('What appears in the quote',[
   ('Equipment BOM','Exact part numbers, configuration or option codes, quantity, price and whether stock is reserved or subject to confirmation.'),
   ('Scoped services','Separate staging, configuration, delivery, on-site installation and after-sales or cross-border options. Define who owns each step.')])],
  [('request-a-quote','Build a project RFQ'),('technology-catalogue','Look up a model or SKU'),('supplier-standards','Review sourcing controls'),('rfq-checklist','Hardware RFQ Checklist')]),
 'deployment': (
  'Deployment & Site Handover',
  'Define who receives, stages, installs and accepts the equipment before it ships. Include these services with a GTG hardware order or request them for equipment already purchased.',
  [('Delivery gates',[
   ('Design and change approval','Record the approved BOM, site owners, scheduled change window, backup and rollback responsibilities, outage limits and tests. Confirm who can approve deviations.'),
   ('Receiving and staging','Inspect condition, reconcile shipment against the approved BOM, log serials and asset tags through an agreed secure channel, and record shortages before dispatch to site.'),
   ('Installation and cutover','Check rack, weight, power and network prerequisites. Confirm who installs, configures and migrates workloads. Handle credentials through the client’s approved process, not the RFQ.'),
   ('Acceptance and closeout','Record acceptance tests, deviations and owners, as-installed inventory, support responsibilities and sign-off. Arrange returns or RMA only if included in scope.')]),
   ('Split the responsibilities',[
   ('GTG scope','Supply, staging, site scheduling, installation coordination, cross-border services or asset records as quoted.'),
   ('Customer or integration team','Provide authorised site access, network and security standards, approved outage and change windows, validation owner and handover approver.')])],
  [('site-readiness','Open the readiness guide'),('technology-supply-chain','Technology supply chain'),('after-sales','Warranty & replacement support')]),
 'channel-sourcing': (
  'Channel & Sourcing',
  'Choose the right route for an enterprise order, reseller opportunity or supplier proposal. Brand references support identification; they do not imply a partnership or appointment.',
  [('Engagement routes',[
   ('Enterprise procurement','Bring a platform, part number, tender BOM or specification. GTG will confirm the supply route, product condition, warranty and availability at quotation.'),
   ('Reseller or systems integrator','Identify your role, project territory and scope, whether GTG should quote hardware only, and restrictions on end-customer contact. Agree confidentiality and opportunity handling in writing.'),
   ('Supplier, distributor or OEM','Provide your legal entity, product coverage and territories, stock source, available warranty routes, return terms and traceability. GTG will review evidence before using a supply route.')]),
   ('Controls before a commitment',[
   ('Product integrity and origin','Check seller identity, source documents and item identity, including exact SKU, serials where applicable and condition.'),
   ('Warranty and fulfilment','Confirm support region, return arrangements, lead-time basis, delivery terms and the responsible parties.')])],
  [('channel-partners','Channel & Supplier Enquiries'),('supplier-standards','Supplier & Responsible Sourcing'),('contact','Contact GTG')]),
 'channel-partners': (
  'Channel & Supplier Enquiries',
  'For resellers, systems integrators, OEM teams, distributors and component suppliers to discuss a defined project or supply capability.',
  [('What to include',[
   ('Reseller or integrator enquiry','Company, role, territory, opportunity reference, product families, estimated quantities, quote deadline and what GTG should handle. Indicate whether end-user contact is prohibited or by consent only.'),
   ('Supplier introduction','Registered entity, territory, product categories, channel relationship if claimed, stock location, price and lead-time basis, condition, warranty routes, and return policy. Avoid posting customer data or credentials.'),
   ('International programme','Provide countries, ship-from and destination, each party’s commercial role, on-site scope if needed and restrictions on onward sale or deployment.')]),
   ('What enquiry does and does not mean',[
   ('Conflict and disclosure check','GTG discusses opportunity overlap and permitted information sharing before a sourcing route is selected.'),
   ('No automatic appointment','An enquiry does not create exclusivity, authorization, deal registration, a supplier account or a guaranteed commercial outcome.')])],
  [('supplier-standards','Review responsible sourcing'),('contact','Contact GTG'),('request-a-quote','Build an equipment RFQ')]),
 'supplier-standards': (
  'Supplier & Responsible Sourcing',
  'Use documented supply routes and establish the identity, condition and support coverage of the equipment before committing to an order.',
  [('Supplier and item checks',[
   ('Identity and permission','Verify legal entity and payment details by an approved independent process. Request evidence for claimed OEM authorization or distribution rights relevant to the territory and product.'),
   ('Equipment identity','Reconcile OEM part number, revision, options, condition and package contents across the offer, order and receiving records. Check traceability for serialised goods when applicable.'),
   ('Warranty and returns','Confirm support provider, destination coverage, term, service level, dead-on-arrival handling and RMA route. Do not assume parallel or cross-border sourcing has local warranty.'),
   ('Trade and exception review','Identify destination, end-use restrictions and handling needs when applicable. Escalate unverifiable origin, conflicting part IDs, resale restrictions or other gaps before commitment.')]),
   ('Buyer visibility',[
   ('Show material differences','Separate new, refurbished or other agreed condition; disclose any non-standard warranty and deviations from the requested BOM.'),
   ('Keep a decision record','Record who approved the sourcing route, substitutions, exceptions and final commercial terms.')])],
  [('channel-partners','Discuss a supply route'),('sourcing-quotation','See the quotation process'),('technology-supply-chain','Cross-border and returns scope')]),
 'rfq-checklist': (
  'Hardware RFQ Checklist',
  'Give GTG enough detail to quote the right equipment without guessing. Use separate entries for installed hardware, required changes and optional alternatives.',
  [('Build a usable request',[
   ('Start with the project','Enter your own RFQ or tender reference, delivery site and target date. State whether this is an installed upgrade, an approved BOM, a spare or deployment-only.'),
   ('Describe the baseline','Record installed make, model or platform number, current components and relevant firmware or software. Count identical machines; create separate groups when configurations differ.'),
   ('Specify the changes','Use one upgrade line for each requested part or requirement: for example, memory, drive, NIC, accessory or support. Record quantity per machine, target specifications, any retained components and whether an exact part is mandatory.'),
   ('Check accessory and service scope','Include cables, rails, caddies, power supplies, licences and warranty as applicable. Separate supply-only from staging, installation or validation.'),
   ('Review before export','Check the request code, site readiness, units per machine, extended totals and explicit asks for compatibility review. Do not include credentials, sensitive inventory or customer records in this test.')]),
   ('Example: two identical rack servers',[
   ('Installed','Select the actual server model and describe the present memory and drive population. No upgrade fit is assumed from the model alone.'),
   ('Requested change','Enter four DIMMs per machine: the draft shows eight in total. Record the required capacity per DIMM and constraints. If no approved SKU is known, ask GTG to validate the population and propose a part for approval.')])],
  [('request-a-quote','Open the RFQ builder'),('technology-catalogue','Find your installed model'),('site-readiness','Deployment Readiness Guide')]),
 'site-readiness': (
  'Deployment Readiness Guide',
  'Use this checklist with facilities, IT and the installation team. Confirm every dependency and assign an owner before equipment is released.',
  [('Before dispatch',[
   ('Receiving and access','Confirm the site owner, access window, delivery contact, route from loading bay to rack, equipment restrictions, security clearance and secure staging location.'),
   ('Physical environment','Check rack units and depth, mounting rail compatibility, weight and clearance, power feeds, connector/PDU types, cooling and grounding with site owners.'),
   ('Network and system readiness','Agree port assignment, addressing responsibilities, approved firmware or image baseline, test environment, dependencies, backup status and a rollback decision point.')]),
   ('During and after installation',[
   ('Installation owner','Name who unpacks, racks, cables, powers up, configures and migrates. Set escalation contacts and limits for the change window.'),
   ('Acceptance owner','Define known-good checks, evidence, asset inventory and exception handling. Have the customer sign the approved handover or track open items to closure.'),
   ('Operational support','Record who owns warranty tickets, spare stock, replacements, return transport and coverage start dates. Transfer any sensitive records through approved channels.')])],
  [('deployment','Deployment & Site Handover'),('rfq-checklist','Hardware RFQ Checklist'),('after-sales','Warranty & replacement support')])
}
expert_detail = {
 'digital-infrastructure':('Plan a hardware refresh',[('Baseline and capacity','Capture compute, storage, interfaces, power and support lifecycle. Separate bottlenecks from parts that should stay in service.'),('Scope and acceptance','Compare expansion against replacement; define supported configurations, migration owner, rollback plan and workload checks.')], 'data-centre-refresh'),
 'security-resilience':('Scope a resilience improvement',[('Dependencies and support','Document the firewall or network platform, approved firmware, licences, redundancy and support expiry. Never put credentials or detailed security topology into the test RFQ.'),('Change approval','Agree who approves configuration changes, tests failover and recovery and confirms rollback. Hardware supply does not itself constitute security assurance.')], 'security-uplift'),
 'employee-digital-workplace':('Define a rollout configuration',[('Device profiles','Group by user role, operating system image, endpoints, docks, display and collaboration platform. Include warranty and spares.'),('Rollout and handover','Pilot one profile, confirm imaging and enrolment responsibility and track replacement and support per site.')], 'workplace-rollout'),
 'customer-facing-technology':('Scope equipment for service locations',[('Site variants','Define branch or service-desk footprint, screens, printers or kiosks, integration constraints and local connectivity.'),('Pilot and acceptance','Confirm approved peripherals and drivers, training and handover owners, and what tests must pass before rollout.')], 'branch-customer-service'),
 'operations-digitisation':('Translate operating needs into equipment',[('Workflow and devices','Identify the process, environmental limits and integration needs before choosing scanners, printers, network equipment or workstations.'),('Deployment controls','Pilot with operators, agree spares and onsite support, and verify throughput, coverage or print quality with measurable tests.')], 'warehouse-digitisation'),
}
updated_faqs = [
 ('Can I quote an upgrade without knowing the upgrade part number?', 'Yes. Enter the installed make and model, then specify the desired change on an upgrade line. Select “Validate before quoting” or request an equivalent for approval. Catalogue references do not establish part compatibility.'),
 ('What is the GTG request code, and can I use my own reference?', 'A code is created in the browser for this draft and included in the export. You can also enter your own RFQ or tender reference. Neither code creates a submitted request or a tracking record.'),
 ('How are machine and line quantities handled?', 'Within a machine group, the line quantity is per machine. The draft multiplies it by the number of identical machines. Standalone line quantities are total quantities, not multiplied.'),
 ('Can I paste a BOM?', 'For exact parts, paste one part number per line with an optional comma and quantity. This adds standalone lines; an installed-machine upgrade should be grouped under its platform separately.'),
 ('Can I source hardware only or request deployment separately?', 'Yes. Choose equipment supply only, supply and deployment, or deployment for customer-owned equipment. Responsibilities, scope, lead time and acceptance are confirmed in the quote.'),
 ('Does a catalogue reference mean in stock, endorsed or authorised?', 'No. References identify equipment that buyers may request. Availability, condition, compatibility, support and sourcing route must be checked; a listing is not an OEM appointment.'),
 ('Does the test RFQ send my information to GTG?', 'No. It prepares a local draft for copy or download. Use sample data. The test page does not create a CRM record or send email.')
]
