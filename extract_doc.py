import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

path = Path(r"c:\Users\mihir\Downloads\DSA_Final_Project_Mihir_Suhanda\Project_DSA .docx")
with zipfile.ZipFile(path) as z:
    data = z.read("word/document.xml")

root = ET.fromstring(data)
ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
paras = []
for p in root.findall(".//w:p", ns):
    texts = [t.text for t in p.findall(".//w:t", ns) if t.text]
    if texts:
        paras.append("".join(texts))

print("\n".join(paras))
