import xml.etree.ElementTree as ET

tree = ET.parse("data/raw/sarit/vatsyayana-nyayabhasya.xml")
root = tree.getroot()
for div in root.iter("{http://www.tei-c.org/ns/1.0}div"):
    head = div.find("{http://www.tei-c.org/ns/1.0}head")
    htxt = "".join(head.itertext()) if head is not None else ""
    txt = "".join(div.itertext())
    if "pratyakṣānumāna" in txt:
        xml_id = div.get("{http://www.w3.org/XML/1998/namespace}id", "")
        print(f"div id={xml_id} head={htxt}")
        for p in div.findall("{http://www.tei-c.org/ns/1.0}p"):
            ptxt = "".join(p.itertext()).strip()
            if "pratyakṣānumāna" in ptxt:
                print(f"  matching p: {ptxt[:120]}")
