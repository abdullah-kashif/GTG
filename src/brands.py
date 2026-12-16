"""Manufacturer names and product families observed in the earlier IT industry sample.
Records inform enquiry labels, not GTG availability, authorization or assortment.
"""
brands = {
 'dell': ('Dell Technologies', 'Example families: PowerEdge servers, PowerStore storage and Latitude business devices.', ['servers-storage','business-endpoints']),
 'hp': ('HP', 'Example families: EliteBook and ProBook business computers and LaserJet printers.', ['business-endpoints','printing-capture']),
 'hpe': ('Hewlett Packard Enterprise (HPE)', 'Example families: ProLiant servers and Alletra storage.', ['servers-storage']),
 'lenovo': ('Lenovo', 'Example families: ThinkPad business laptops and ThinkSystem servers and components.', ['business-endpoints','servers-storage','spares-components']),
 'cisco': ('Cisco', 'Example equipment: Catalyst switches and enterprise wireless access points.', ['networking-security','optics-cabling']),
 'juniper': ('Juniper Networks', 'Example family: SRX network-security gateways.', ['networking-security']),
 'fortinet': ('Fortinet', 'Example family: FortiGate network-security appliances.', ['networking-security','software-entitlements']),
 'huawei': ('Huawei', 'Example families: CloudEngine switches and AirEngine wireless access points.', ['networking-security','telecom-edge']),
 'vertiv': ('Vertiv', 'Example equipment: Liebert UPS and power modules.', ['racks-power-cooling','spares-components']),
 'poly': ('Poly', 'Example family: Poly Studio conference-room video and audio equipment.', ['workplace-collaboration']),
}
brand_groups=[
 ('Compute, storage & business devices',['dell','hp','hpe','lenovo']),
 ('Enterprise networks & security',['cisco','juniper','fortinet','huawei']),
 ('Power & workplace collaboration',['vertiv','poly']),
]
brand_labels = {
 'servers-storage':'Servers, Storage & Backup',
 'business-endpoints':'Business Endpoints',
 'printing-capture':'Printing, Scanning & Barcode',
 'spares-components':'Components & Spares',
 'networking-security':'Networking & Security Hardware',
 'optics-cabling':'Optics & Cabling',
 'software-entitlements':'Software & Licensing',
 'telecom-edge':'Telecom & Edge Infrastructure',
 'racks-power-cooling':'Racks, Power & Cooling',
 'workplace-collaboration':'Workplace & Collaboration',
}

# Additional references reconciled to stated manufacturer/family strings in
# earlier Pakistan IT import descriptions. They are not availability statements.
expanded_groups = [
 ('Compute, storage & platform hardware', [
  ('ibm','IBM','Example equipment: enterprise servers and compatible infrastructure accessories.',['servers-storage','spares-components']),
  ('oracle','Oracle','Example equipment: private-cloud platform appliances and platform-specific components.',['servers-storage','software-entitlements']),
  ('fujitsu','Fujitsu','Example equipment: server hardware by approved model and configuration.',['servers-storage']),
  ('netapp','NetApp','Example equipment: enterprise storage systems and compatible drives.',['servers-storage']),
  ('synology','Synology','Example equipment: RackStation network-attached storage.',['servers-storage']),
  ('intel','Intel','Example components: Xeon processors referenced in server configurations.',['servers-storage','spares-components']),
  ('amd','AMD','Example components: EPYC processors referenced in server configurations.',['servers-storage','spares-components']),
  ('nvidia','NVIDIA','Example components: graphics adapters by approved platform and part number.',['business-endpoints','spares-components']),
  ('samsung','Samsung','Example components: enterprise SAS and NVMe solid-state drives.',['servers-storage','spares-components']),
  ('seagate','Seagate','Example components: disk drives and compatible storage arrays.',['servers-storage','spares-components']),
  ('western-digital','Western Digital','Example components: internal HDDs and SATA solid-state drives.',['servers-storage','spares-components']),
  ('kingston','Kingston','Example components: solid-state drives by capacity and interface.',['spares-components']),
 ]),
 ('Business devices, voice & document capture', [
  ('acer','Acer','Example equipment: notebooks by model and configuration.',['business-endpoints']),
  ('asus','ASUS','Example equipment: compact computers and model-specific accessories.',['business-endpoints']),
  ('logitech','Logitech','Example equipment: business headsets and workplace peripherals.',['workplace-collaboration','communications-voice']),
  ('yealink','Yealink','Example equipment: meeting-room and collaboration hardware.',['workplace-collaboration','communications-voice']),
  ('jabra','Jabra','Example equipment: PanaCast conferencing devices and Evolve headsets.',['workplace-collaboration','communications-voice']),
  ('avaya','Avaya','Example equipment: IP phones and voice-platform hardware.',['communications-voice']),
  ('epson','Epson','Example equipment: receipt and counter printers by approved interface.',['printing-capture','retail-frontline']),
  ('brother','Brother','Example equipment: multifunction printing devices.',['printing-capture']),
  ('arca','ARCA','Example equipment: document scanners and counter peripherals.',['printing-capture','specialist-banking-devices']),
  ('panini','Panini','Example equipment: document capture hardware for approved workflows.',['printing-capture','specialist-banking-devices']),
 ]),
 ('Enterprise networks, telecom & security', [
  ('hpe-aruba','HPE Aruba Networking','Example equipment: enterprise switches and wireless network hardware.',['networking-security']),
  ('arista','Arista Networks','Example equipment: enterprise network switches by approved port and interface requirements.',['networking-security']),
  ('ubiquiti','Ubiquiti','Example family: UniFi wireless network equipment.',['networking-security']),
  ('tp-link','TP-Link','Example equipment: network routers and wireless devices.',['networking-security']),
  ('d-link','D-Link','Example equipment: switches, network cabling and connectivity accessories.',['networking-security','optics-cabling']),
  ('ruijie','Ruijie Networks','Example equipment: indoor wireless access points.',['networking-security']),
  ('zte','ZTE','Example equipment: optical connectivity products by approved project specification.',['telecom-edge','optics-cabling']),
  ('ericsson','Ericsson','Example equipment: carrier radio-link hardware by specified model.',['telecom-edge']),
  ('palo-alto','Palo Alto Networks','Example equipment: PA-series network-security appliances.',['networking-security']),
  ('sonicwall','SonicWall','Example equipment: firewall appliances by confirmed capacity and subscription requirements.',['networking-security']),
 ]),
 ('Physical security, power & software', [
  ('axis','Axis Communications','Example equipment: fixed network cameras and compatible accessories.',['physical-security']),
  ('hikvision','Hikvision','Example equipment: fixed network cameras by approved model.',['physical-security']),
  ('dahua','Dahua Technology','Example equipment: IP cameras for approved site-security requirements.',['physical-security']),
  ('apc','APC by Schneider Electric','Example equipment: Symmetra power modules and Easy UPS equipment.',['racks-power-cooling','spares-components']),
  ('schneider','Schneider Electric','Example equipment: power and site-control hardware to approved specifications.',['racks-power-cooling']),
  ('microsoft','Microsoft','Example requests: Windows and Office licences, subject to eligibility and licensing route.',['software-entitlements']),
  ('vmware','VMware','Example requests: VMware requirements specified with server infrastructure, subject to licensing and fulfilment confirmation.',['software-entitlements','servers-storage']),
 ]),
]
for group, rows in expanded_groups:
 for slug,name,description,categories in rows:
  assert slug not in brands
  brands[slug]=(name,description,categories)
 brand_groups.append((group,[entry[0] for entry in rows]))

brand_labels.update({
 'communications-voice':'IP Telephony & Contact Centre Hardware',
 'physical-security':'Physical Security Hardware',
 'retail-frontline':'Retail POS & Frontline Hardware',
 'specialist-banking-devices':'Specialist Banking Devices',
})
# Aliases improve search without implying that sub-brands are separate OEM appointments.
brand_aliases={
 'dell':'dell emc poweredge powerstore latitude','hpe':'hp enterprise proliant alletra',
 'hp':'hewlett packard elitebook probook laserjet','lenovo':'thinkpad thinksystem',
 'hpe-aruba':'aruba aruba networking','poly':'polycom hp poly studio',
 'palo-alto':'pa networks pan','fortinet':'fortigate',
 'western-digital':'wd wd blue ultrastar','ubiquiti':'unifi ubiquiti networks',
 'tp-link':'tplink','d-link':'dlink','apc':'schneider symmetra easy ups',
 'axis':'axis camera','microsoft':'ms windows office','vmware':'broadcom virtualization',
}
