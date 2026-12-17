def server_builder():
    return '''
<section class="builder-panel server-config" id="server-config" aria-labelledby="server-title">
 <div class="builder-heading"><h2 id="server-title">Server BOM configurator</h2><p>Enter the buyer’s server part number or choose an OEM family. Set the capacity targets and add the resulting sales BOM to this RFQ.</p></div>
 <div class="server-lookup">
  <label>Server part number or model<input type="search" id="server-lookup" placeholder="UCSC-C220-M7S or HPE DL380 Gen11" maxlength="110" spellcheck="false"></label>
  <button type="button" class="btn alt" id="server-find" disabled>Find platform</button>
 </div>
 <details class="server-browse" id="server-browse"><summary>Browse OEM, product family and chassis</summary>
  <div class="fields">
   <label>OEM<select id="server-oem"><option value="">Choose OEM</option></select></label>
   <label>Server family<select id="server-family" disabled><option value="">Choose server family</option></select></label>
   <label class="full">Model and chassis SKU<select id="server-model" disabled><option value="">Choose model and chassis</option></select></label>
  </div>
 </details>
 <div class="server-quick" aria-label="Supported test profiles">
  <button type="button" data-server-preset="UCSC-C220-M7S">Cisco C220 M7S</button>
  <button type="button" data-server-preset="UCSC-C240-M7SX">Cisco C240 M7SX</button>
  <button type="button" data-server-preset="P52534-B21">HPE DL380 Gen11 8SFF CTO</button>
 </div>
 <div id="server-match" aria-live="polite"></div>
 <div id="server-controls" hidden>
  <div class="server-path" id="server-path"></div>
  <div id="server-sources" class="server-sources"></div>
  <p class="field-help">The starting values are editable estimates, not workload sizing. Quantities are per machine unless shown as totals.</p>
  <fieldset class="server-layer"><legend>Project &amp; compute</legend>
   <div class="fields">
    <label>Use case<select id="server-mode"><option value="new">New server build</option><option value="upgrade">Installed server upgrade — target only</option></select></label>
    <label>Workload<select id="server-workload"><option>General infrastructure</option><option>Virtualisation</option><option>Database or application</option><option>Storage or backup node</option><option>Other — specify in project brief</option></select></label>
    <label>Identical servers<input id="server-quantity" type="text" inputmode="numeric" maxlength="4" value="1"></label>
    <label>Processor<select id="server-cpu"></select></label>
    <label>Processors per server<select id="server-sockets"></select></label>
   </div>
  </fieldset>
  <fieldset class="server-layer"><legend>Memory</legend>
   <div class="fields">
    <label>Minimum RAM per server (GB)<input id="server-memory" type="text" inputmode="numeric" maxlength="4" value="128"></label>
    <label>DIMM size<select id="server-preferred"><option value="">Recommend a matched set</option><option value="16">16 GB</option><option value="32">32 GB</option><option value="64">64 GB</option></select></label>
   </div>
  </fieldset>
  <fieldset class="server-layer"><legend>Data storage</legend>
   <div class="fields">
    <label>Minimum usable capacity per server (TB)<input id="server-storage" type="text" inputmode="decimal" maxlength="8"></label>
    <label>Drive profile<select id="server-drive"></select></label>
    <label>RAID / storage method<select id="server-raid"></select></label>
   </div>
  </fieldset>
  <details class="server-layer"><summary>Power, software and support</summary>
   <div class="fields">
    <label>Power supplies<select id="server-redundant"><option value="yes">Redundant pair</option><option value="no">Single power supply</option></select></label>
    <label>Software supply<select id="server-software"><option value="quote">Request software and licensing review</option><option value="customer">Customer supplies licences</option></select></label>
    <label>Support term<select id="server-support"><option value="">To be agreed</option><option value="3">3 years</option><option value="5">5 years</option></select></label>
   </div>
  </details>
  <div id="server-errors" class="rfq-error" role="alert" hidden></div>
  <div id="server-output" hidden>
   <h3>Calculated server BOM</h3>
   <p id="server-calculation" role="status"></p>
   <div class="server-table-wrap" tabindex="0" aria-label="Server BOM table, scroll horizontally if needed">
    <table class="server-table"><thead><tr><th scope="col">Layer / item</th><th scope="col">OEM part number</th><th scope="col">Per server</th><th scope="col">Total</th><th scope="col">Sales review</th></tr></thead><tbody id="server-output-lines"></tbody></table>
   </div>
   <ul id="server-notes" class="server-notes"></ul>
   <button type="button" class="btn" id="server-apply">Add server BOM to RFQ</button>
  </div>
 </div>
 <p id="server-status" class="field-help" role="status"></p>
 <noscript><p>JavaScript is required for server BOM rules.</p></noscript>
</section>'''
