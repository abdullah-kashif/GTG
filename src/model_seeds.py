"""Curated model patterns. Newer OEM references are not counted as imports."""
D='https://www.dell.com/support/kbdoc/en-pk/000203856/poweredge-rack-and-tower-servers-hardware-tech-specifications-documentation-videos'
P='https://www.dell.com/en-us/infohub/articles/dell-powerstore-introduction-to-gen-1-gen-2-platforms'
C='https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-9200-series-switches/nb-06-cat9200-ser-data-sheet-cte-en.html'
C93='https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-9300-series-switches/nb-06-cat9300-ser-data-sheet-cte-en.html'
H='https://www.hpe.com/int/en/collaterals/collateral.a50004307enw.html'
F='https://www.fortinet.com/resources/data-sheets/fortigate-400f-series'
# id, OEM key, model, product category, equipment type, exact-ish description match,
# OEM reference URL (when verified), exact part number (when identified), relevant solution
S=[
 ('dell-r660','dell','PowerEdge R660','servers-storage','Rack server',r'POWER\s*EDGE\s*R660\b',D,'','data-centre-refresh'),
 ('dell-r760','dell','PowerEdge R760','servers-storage','Rack server',r'POWER\s*EDGE\s*R760\b',D,'','data-centre-refresh'),
 ('dell-r760xs','dell','PowerEdge R760xs','servers-storage','Rack server',r'POWER\s*EDGE\s*R760XS\b',D,'','data-centre-refresh'),
 ('dell-r450','dell','PowerEdge R450','servers-storage','Rack server',r'POWER\s*EDGE\s*R450\b',D,'','data-centre-refresh'),
 ('dell-powerstore-500t','dell','PowerStore 500T','servers-storage','Storage array',r'POWER\s*STORE\s*500T\b',P,'','hybrid-infrastructure'),
 ('dell-powerstore-3200t','dell','PowerStore 3200T','servers-storage','Storage array',r'POWER\s*STORE\s*3200T\b',P,'','hybrid-infrastructure'),
 ('dell-powerstore-5200t','dell','PowerStore 5200T','servers-storage','Storage array',r'POWER\s*STORE\s*5200T\b',P,'','hybrid-infrastructure'),
 ('hpe-dl380-gen10','hpe','ProLiant DL380 Gen10','servers-storage','Rack server',r'\bDL380\s*GEN\s*10\b','','','refresh-lifecycle'),
 ('hpe-dl380-gen11','hpe','ProLiant DL380 Gen11','servers-storage','Rack server',r'\bDL380\s*GEN\s*11\b',H,'','data-centre-refresh'),
 ('hpe-dl360-gen11','hpe','ProLiant DL360 Gen11','servers-storage','Rack server',r'\bDL360\s*GEN\s*11\b','','','data-centre-refresh'),
 ('netapp-asa-c800','netapp','ASA C800','servers-storage','Storage array',r'\bASA\s+C800\b','','','hybrid-infrastructure'),
 ('cisco-c9200l-24t','cisco','Catalyst C9200L-24T-4G-E','networking-security','Network switch',r'\bC9200L-24T-4G-E\b',C,'C9200L-24T-4G-E','site-connectivity'),
 ('cisco-c9200l-24p','cisco','Catalyst C9200L-24P-4G-E','networking-security','Network switch',r'\bC9200L-24P-4G-E\b',C,'C9200L-24P-4G-E','site-connectivity'),
 ('cisco-c9200l-48p','cisco','Catalyst C9200L-48P-4G-E','networking-security','Network switch',r'\bC9200L-48P-4G-E\b',C,'C9200L-48P-4G-E','site-connectivity'),
 ('cisco-c9300-48p','cisco','Catalyst C9300-48P-A','networking-security','Network switch',r'\bC9300-48P-A\b',C93,'C9300-48P-A','site-connectivity'),
 ('cisco-c9120axe','cisco','Catalyst C9120AXE-G','networking-security','Wireless access point',r'\bC9120AXE-G\b','','C9120AXE-G','site-connectivity'),
 ('cisco-cw9166i','cisco','Catalyst CW9166I-ROW','networking-security','Wireless access point',r'\bCW9166I-ROW\b','','CW9166I-ROW','site-connectivity'),
 ('fortinet-401f','fortinet','FortiGate 401F','networking-security','Firewall appliance',r'FORTI\s*GATE[-\s]*401F\b',F,'','security-uplift'),
 ('fortinet-601f','fortinet','FortiGate 601F','networking-security','Firewall appliance',r'FORTI\s*GATE[-\s]*601F\b','','','security-uplift'),
 ('juniper-srx1600','juniper','SRX1600','networking-security','Firewall appliance',r'\bSRX1600\b','https://www.juniper.net/gb/en/products/security/srx-series/srx1600-firewall-datasheet.html','','security-uplift'),
 ('lenovo-t14-gen5','lenovo','ThinkPad T14 Gen 5','business-endpoints','Business laptop',r'THINKPAD\s+T14\s*(?:GEN\s*5|G5)\b','https://psref.lenovo.com/product/ThinkPad/ThinkPad_T14_Gen_5_Intel','','workplace-rollout'),
 ('lenovo-e14-gen6','lenovo','ThinkPad E14 Gen 6','business-endpoints','Business laptop',r'THINKPAD\s+E14\s*(?:GEN\s*6|G6)\b','','','workplace-rollout'),
 ('hp-elitebook-660-g11','hp','EliteBook 660 G11','business-endpoints','Business laptop',r'ELITEBOOK\s+660[^,;]{0,24}\bG11\b','https://support.hp.com/ph-en/document/ish_10387904-10390372-16','','workplace-rollout'),
 ('hp-elitebook-860-g11','hp','EliteBook 860 G11','business-endpoints','Business laptop',r'ELITEBOOK\s+860[^,;]{0,24}\bG11\b','','','workplace-rollout'),
 ('poly-studio-x52','poly','Poly Studio X52','workplace-collaboration','Meeting-room video bar',r'POLY\s+STUDIO\s+X52\b','','','workplace-rollout'),
 ('avaya-j139','avaya','J139','communications-voice','IP phone',r'AVAYA\s+J139\b','','','branch-customer-service'),
 ('epson-tm-t88vi','epson','TM-T88VI','printing-capture','Receipt printer',r'EPSON\s+TM[- ]T88VI\b','','','warehouse-digitisation'),
 ('vertiv-liebert-ita2','vertiv','Liebert ITA2','racks-power-cooling','UPS',r'\b(?:LIEBERT|VERTIV)\b.{0,85}\bITA[- ]?2\b|\bITA[- ]?2\b.{0,85}\b(?:LIEBERT|VERTIV)\b','','','data-centre-refresh'),
 ('dell-r770','dell','PowerEdge R770','servers-storage','Rack server',None,'https://www.dell.com/en-in/shop/ipovw/poweredge-r770','','data-centre-refresh'),
 ('hpe-dl380-gen12','hpe','ProLiant Compute DL380 Gen12','servers-storage','Rack server',None,'https://www.hpe.com/int/en/collaterals/collateral.a00073551enw.html','','data-centre-refresh'),
 ('cisco-c9350-series','cisco','C9350 Series','networking-security','Network switch',None,'https://www.cisco.com/site/us/en/products/collateral/networking/switches/c9350-series-smart-switches/c9350-series-smart-switches-ds.html','','site-connectivity'),
 ('fortinet-400g-series','fortinet','FortiGate 400G Series','networking-security','Firewall appliance',None,'https://www.fortinet.com/content/dam/fortinet/assets/data-sheets/pdf/fortigate-400g-series.pdf','','security-uplift'),
 ('lenovo-t14-gen7','lenovo','ThinkPad T14 Gen 7 (Intel)','business-endpoints','Business laptop',None,'https://psref.lenovo.com/product/ThinkPad/ThinkPad_T14_Gen_7_Intel','','workplace-rollout'),
 ('hp-elitebook-6-g1i','hp','EliteBook 6 G1i (16-inch)','business-endpoints','Business laptop',None,'https://support.hp.com/in-en/document/ish_12125758-12126176-16','','workplace-rollout'),
]
