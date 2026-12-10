import xml.etree.ElementTree as ET

tree = ET.parse("data/raw/sarit/vatsyayana-nyayabhasya.xml")
root = tree.getroot()
div = root.find('.//*[@{http://www.w3.org/XML/1998/namespace}id="nyāyabhāṣya__1.1.3"]')
if div is not None:
    print("Full XML of 1.1.3:")
    print(ET.tostring(div, encoding="unicode")[:1000])
