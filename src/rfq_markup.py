from html import escape as E
from server_markup import server_builder

def project_form(journeys, product_options, brand_options):
    options=''.join(f'<option value="{k}">{E(v[0])}</option>' for k,v in journeys.items())
    groups=''.join(f'<div class="fields full" data-path-fields="{k}"><label>{E(v[2])}<input name="context_{k}" maxlength="250"></label><label>{E(v[3])}<input name="scope_{k}" maxlength="250"></label></div>' for k,v in journeys.items())
    return f'''
<section class="wrap block builder-wrap">
 <noscript><p class="note">Enable JavaScript to build a private test RFQ. Nothing is submitted by this page.</p></noscript>
 <form id="project-rfq" method="dialog" autocomplete="off">
 <div class="rfq-layout">
 <div class="rfq-work">
{server_builder()}
 <section class="builder-panel" id="rfq-brief">
 <div class="builder-heading"><h2>Project brief</h2><p>Choose the job first; exact models are optional.</p></div>
 <div class="fields">
 <label class="full">What do you need?<select id="project-path" name="intent">{options}</select><span class="field-help" id="project-path-note"></span></label>
 <label>Company<input required name="company" maxlength="100" placeholder="Example company"></label>
 <label>Delivery or deployment site<input required name="site" maxlength="100" placeholder="City, facility or rollout region"></label>
 <label>Buyer’s RFQ or tender reference <span class="optional">(optional)</span><input name="buyer_reference" maxlength="80" placeholder="Project reference or tender code"></label>
 <label>Required date<input type="date" name="target_date"></label>
 <label>OEM preference<select name="brand_policy"><option>Recommend an option</option><option>Exact OEM or model required</option><option>Approved alternatives welcome</option></select></label>
 <label>Delivery scope<select name="delivery_scope"><option>To be agreed</option><option>Equipment supply only</option><option>Supply and deployment</option><option>Deployment for customer-owned equipment</option><option>Warranty replacement or return</option></select></label>
 {groups}
 <label class="full">Project or equipment requirement<textarea name="details" maxlength="3000" placeholder="Target outcome, acceptance criteria or scope exclusions."></textarea></label>
 </div></section>
 <section class="builder-panel" id="rfq-equipment">
 <div class="builder-heading"><h2>Equipment and upgrade lines</h2><p>For an installed machine, add an asset group. For new hardware, tenders and spares, add standalone lines. Deployment-only requests can skip this section.</p></div>
 <div class="actions"><button id="add-asset" class="btn" type="button">Configure an existing machine</button><button id="add-project-line" class="btn alt" type="button">Add a standalone line</button></div>
 <div id="server-rfq-groups"></div><div id="project-assets"></div><div id="project-lines"></div>
 <details class="bulk-entry" id="bulk-entry"><summary>Paste multiple part numbers</summary><p>Use one part number per line, optionally followed by a comma and quantity. These are standalone lines; use an asset group for per-machine quantities.</p><label>Part numbers and quantities<textarea id="bulk-codes" maxlength="6000" placeholder="C9200L-24P-4G-E, 2"></textarea></label><button type="button" class="btn alt" id="bulk-add">Add part-number lines</button><p role="status" id="bulk-status"></p></details>
 <p id="project-error" class="rfq-error" role="alert" hidden></p>
 </section>
 <section class="builder-panel" id="rfq-review">
 <div class="builder-heading"><h2>Review your RFQ</h2><p>Check per-machine quantities, required specifications and items that GTG needs to verify.</p></div>
 <button class="btn" id="prepare-project-rfq" type="submit" disabled>Prepare Test RFQ</button>
 <div id="result" hidden><h3>Your RFQ draft</h3><pre id="summary" tabindex="-1"></pre><div class="actions"><button class="btn alt" id="project-copy" type="button">Copy Draft</button><button class="btn alt" id="project-download" type="button">Download Draft</button><button class="btn alt" id="project-bom" type="button">Download BOM CSV</button></div><p id="result-status" role="status"></p></div>
 </section>
 </div>
 <aside class="rfq-rail">
 <div class="builder-panel"><p class="rail-label">GTG request code</p><strong class="request-code" id="request-code">Generated in this tab</strong><p id="line-count" aria-live="polite">No equipment added.</p><nav aria-label="In this RFQ"><a href="#server-config">Server BOM configurator</a><a href="#rfq-brief">Project brief</a><a href="#rfq-equipment">Equipment &amp; upgrades</a><a href="#rfq-review">Review &amp; export</a></nav></div>
 <div class="builder-panel"><h2>Planning guides</h2><a href="/resources/rfq-checklist/" target="_blank" rel="noopener">Hardware RFQ Checklist <span class="optional">(new tab)</span></a><a href="/resources/site-readiness/" target="_blank" rel="noopener">Deployment Readiness Guide <span class="optional">(new tab)</span></a><p class="preview-disclosure">Private test. Use sample data. Drafts stay on your device; nothing is sent. Selected public catalogue reference IDs are kept in this tab.</p></div>
 </aside>
 </div>
 <template id="asset-template">
 <fieldset class="project-asset"><legend>Machine</legend><div class="asset-body">
 <div data-model-picker="installed"></div>
 <div class="fields"><label>Asset group or location<input data-asset="label" maxlength="100" placeholder="Example: Primary data-centre hosts"></label>
 <label>Number of identical machines<input data-asset="qty" type="number" required min="1" max="100000" step="1" value="1"></label>
 <label class="full">Installed configuration<textarea data-asset="baseline" maxlength="1200" placeholder="Current processors, populated DIMMs, drives, adapters, firmware or OS as relevant."></textarea></label>
 <label class="full">Target outcome or configuration<textarea data-asset="target" maxlength="1200" placeholder="What should change, what stays, and what must be tested?"></textarea></label></div>
 <div class="asset-parts"></div><div class="actions"><button class="btn alt" type="button" data-add-part>Add an upgrade line</button><button class="btn quiet" type="button" data-remove-asset>Remove machine</button></div>
 <p class="field-help">Quantities on upgrade lines are per machine. The draft shows their totals for this group.</p></div></fieldset>
 </template>
 <template id="line-template">
 <fieldset class="project-line"><legend>Equipment line</legend><div data-model-picker="quote"></div>
 <div class="fields line-fields"><label>Make / OEM<input data-field="brand" maxlength="100" list="project-brands"></label><label>Model / family<input data-field="model" maxlength="120"></label>
 <label>OEM part number / SKU<input data-field="sku" maxlength="120"></label><label>Equipment type<select data-field="type"></select></label>
 <label><span data-qty-label>Quantity</span><input data-field="qty" type="number" required min="1" max="100000" step="1" value="1"></label><label>Product family<select data-field="category"><option value="">Not specified</option>{product_options}</select></label>
 <label>Line purpose<select data-field="role"><option>Requested equipment</option><option>Add capacity</option><option>Replace existing part</option><option>Required accessory</option><option>Licence or support</option><option>Optional alternative</option></select></label>
 <label>Selection rule<select data-field="policy"><option>Validate before quoting</option><option>Exact part required</option><option>Propose an equivalent for approval</option></select></label>
 <fieldset class="full line-specs" hidden><legend>Required specifications</legend><p class="field-help">Choose a common requirement where available or enter your own. Suggestions are not compatibility checks.</p><div class="fields" data-spec-fields></div></fieldset>
 <label class="full">Variant, exclusions or compatibility notes<textarea data-field="variant" maxlength="650" placeholder="Example: Keep existing boot drives; match current firmware and rails."></textarea></label>
 </div><button class="btn quiet" type="button" data-remove-line>Remove line</button></fieldset>
 </template>
 <datalist id="project-brands">{brand_options}</datalist>
 </form></section>'''
