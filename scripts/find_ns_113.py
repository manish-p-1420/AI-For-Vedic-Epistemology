import xml.etree.ElementTree as ET

tree = ET.parse("data/raw/sarit/vatsyayana-nyayabhasya.xml")
root = tree.getroot()
for el in root.iter():
    txt = "".join(el.itertext())
    if "pratyakṣānumānopamānaśabdāḥ" in txt or "pratyakṣānumāna" in txt:
        tag = el.tag.split("}")[-1]
        xml_id = el.get("{http://www.w3.org/XML/1998/namespace}id", "")
        print(f"Found in tag={tag} id={xml_id}: {txt[:100]}...")
        break
