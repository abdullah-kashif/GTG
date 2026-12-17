/* Deterministic quotation rules. No part number is inferred from a model name. */
(function(root,factory){
  const engine=factory();
  if(typeof module==="object"&&module.exports)module.exports=engine;
  else root.GTGServerRules=engine;
})(typeof window==="undefined"?globalThis:window,()=>{
  "use strict";
  const canon=v=>String(v||"").trim().toUpperCase().replace(/[‐‑‒–—−]/g,"-");
  const words=v=>canon(v).replace(/[^A-Z0-9]+/g," ").trim();
  const toInt=(v,min,max)=>{const n=Number(v);return /^\d+$/.test(String(v).trim())&&Number.isSafeInteger(n)&&n>=min&&n<=max?n:0;};
  function match(data,input){
    if(!canon(input))return {kind:"empty"};
    const exact=data.profiles.find(p=>canon(p.base)===canon(input));
    if(exact)return {kind:"exact",profile:exact};
    const identified=data.identificationOnly.find(p=>canon(p.base)===canon(input));
    if(identified)return {kind:"identify",profile:identified};
    const models=data.profiles.filter(x=>[x.model,...x.aliases].some(n=>words(n)===words(input)));
    return models.length?{kind:"model",profiles:models}:{kind:"unknown"};
  }
  function memory(profile,table,sockets,target,preferred){
    const choices=table.options.filter(([size])=>!preferred||Number(preferred)===size)
      .flatMap(([size,pid])=>profile.moduleCounts.map(perCpu=>({size,pid,perCpu,modules:sockets*perCpu,total:sockets*perCpu*size})))
      .filter(x=>x.total>=target);
    choices.sort((a,b)=>(a.total-b.total)||(
      profile.preferChannels?Math.abs(8-a.perCpu)-Math.abs(8-b.perCpu):0
    )||(a.modules-b.modules));
    return choices[0];
  }
  function usable(raid,count,drive){
    if(raid==="1"&&count===2)return drive;
    if(raid==="5"&&count>=3)return (count-1)*drive;
    if(raid==="10"&&count>=4&&count%2===0)return (count/2)*drive;
    return 0;
  }
  function array(profile,drive,raid,target){
    for(let n=2;n<=profile.availableBays;n++){
      const cap=usable(raid,n,drive.tb);
      if(cap>0&&cap+1e-8>=target)return {n,raw:Number((n*drive.tb).toFixed(3)),cap:Number(cap.toFixed(3)),raid};
    }
    return null;
  }
  function propose(data,p,x){
    const errors=[], notes=[], lines=[];
    const mode=x.mode==="upgrade"?"upgrade":"new", qty=toInt(x.qty,1,1000);
    const cpu=p.cpus.find(a=>a.id===x.cpu);
    const sockets=cpu?toInt(x.sockets,1,cpu.max):0, target=toInt(x.memory,16,4096);
    const preferred=x.preferred&&["16","32","64"].includes(String(x.preferred))?x.preferred:"";
    const storage=/^\d+(?:\.\d+)?$/.test(String(x.storage).trim())?Number(x.storage):NaN;
    const noLocal=x.raid==="external";
    const drive=p.drives.find(d=>d.id===x.drive), raid=String(x.raid);
    if(!qty)errors.push("Enter a machine quantity between 1 and 1,000.");
    if(!cpu||!sockets)errors.push("Select a processor option and a supported socket count.");
    if(!target)errors.push("Enter a whole-number RAM target between 16 and 4,096 GB per machine.");
    if(!noLocal&&(!drive||!Number.isFinite(storage)||storage<=0||storage>500||!["1","5","10"].includes(raid)||p.software&&raid!=="1"))errors.push("Choose a supported drive and RAID mode, and enter a positive usable-capacity target.");
    if(errors.length)return {errors,lines:[],notes:[]};
    const table=data.memory[cpu.memory], ram=memory(p,table,sockets,target,preferred);
    const disk=noLocal?null:array(p,drive,raid,storage);
    if(!ram)errors.push("The selected processor count and pilot DIMM sizes cannot meet this RAM target. Change the DIMM size or supported processor count, or request engineering review.");
    if(!noLocal&&!disk)errors.push("The usable target does not fit the drive, RAID mode and bay limit of this profile. Choose another supported option or request engineering review.");
    if(errors.length)return {errors,lines:[],notes:[]};
    const add=(layer,label,pid,units,detail,status)=>lines.push({layer,label,pid:pid||"",units:units??null,detail:detail||"",status:status||"Proposed"});
    const pick=(layer,item,units,detail,status)=>add(layer,item.name,item.pid,units,detail,status);
    const physical=(layer,label,pid,units,detail,state)=>{
      if(mode==="upgrade")add(layer,label,"",null,(pid?"OEM reference: "+pid+". ":"")+detail+" Target only: reconcile installed hardware before ordering.","Inventory review");
      else add(layer,label,pid,units,detail,state);
    };
    physical("Platform",p.model,p.base,1,p.variant);
    physical("Compute",cpu.name,cpu.pid,sockets,"Confirm workload sizing, firmware and thermals.");
    if(cpu.heat)physical("Cooling","Processor heatsink",cpu.heat,sockets,"One per selected processor; confirm assembly and thermal profile.","Verify inclusion");
    physical("Memory",ram.size+" GB "+table.type,table.standalone?"":ram.pid,ram.modules,ram.total+" GB target build: "+ram.perCpu+" DIMMs per CPU × "+sockets+" CPU"+(sockets===1?"":"s")+"; matched sets. "+(table.standalone?"Stand-alone reference "+ram.pid+"; use the confirmed factory-integrated option for CTO. ":"")+"Actual operating speed depends on CPU and DIMM population.",table.standalone?"Factory option to confirm":"Proposed");
    if(p.dimmBlank&&ram.modules<32)physical("Memory",p.dimmBlank.name,p.dimmBlank.pid,32-ram.modules,"Position and included blanks to be confirmed.","Verify inclusion");
    if(disk){
      physical("Storage",drive.name,drive.pid,disk.n,"RAID "+raid+" · "+disk.raw+" TB raw / "+disk.cap+" TB theoretical usable. Formatting, spare policy and reserve reduce usable space.");
      physical("Storage controller",p.controller.name,p.controller.pid,p.software?null:1,p.software?"Confirm platform modes and approved OS/driver support; do not assume a standalone controller is included or required.":"Verify selected backplane, cable kit and controller firmware.",p.software?"Integrated; review":"Proposed");
      if(p.blank&&p.maxBays>disk.n)physical("Storage",p.blank.name,p.blank.pid,p.maxBays-disk.n,"Confirm blanks supplied with chassis.","Verify inclusion");
    }else{
      add("Storage","External storage or customer-provided data storage","",null,"Local data drives are not included. Confirm storage protocol, connectivity and required boot media.","Scope review");
    }
    for(const [label,pid] of p.dependent){
      if(!disk&&(label.startsWith("Controller")||label.startsWith("RAID")||label.startsWith("Supercap")||label.startsWith("Confirm SATA")))continue;
      physical("Dependencies",label,pid,pid?1:null,pid?"Check factory inclusion and any riser/backplane dependencies.":"Validate in the OEM ordering tool.", "Verify inclusion");
    }
    physical("Networking",p.nic.name,p.nic.pid,1,"Baseline adapter. Confirm port speeds and media, transceivers, redundancy and management network.");
    physical("Power",p.psu.name,p.psu.pid,x.redundant==="no"?1:2,"Verify final wattage, PDU compatibility, redundancy and power cords.");
    physical("Rack mounting",p.rail.name,p.rail.pid,p.rail.pid?1:null,"Confirm rail inclusion and rack depth.", "Verify inclusion");
    add("Boot","Boot media and boot redundancy","",null,"Confirm boot method, available boot slots, endurance and OS support.","Scope review");
    add("Software & licensing",x.software==="customer"?"Customer-provided operating system / hypervisor":"Confirm operating system / hypervisor and licences","",null,"Confirm licensing, support matrix and installation scope; no licence automatically selected.","Scope review");
    add("Warranty & support",x.support==="3"?"3-year support requested":x.support==="5"?"5-year support requested":"Support term to be agreed","",null,"Confirm country coverage, SLA and service entitlement.","Scope review");
    notes.push("Sizing estimate for sales review, not a released OEM order. Confirm workload, region, complete dependencies, lead time, warranty and OEM order validation.");
    if(mode==="upgrade")notes.unshift("Installed upgrade: rows are target specifications, not incremental purchase quantities. Confirm installed CPU, DIMMs, drive backplane, controller, firmware and part inventory.");
    if(disk)notes.push("Capacity is decimal TB before formatting, hot spares, filesystem overhead or operational reserve.");
    return {errors,notes,lines,qty,ram,disk,mode};
  }
  return {match,memory,usable,array,propose};
});
