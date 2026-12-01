from pathlib import Path
import xml.etree.ElementTree as ET
p=Path('android/app/src/main/AndroidManifest.xml')
ns='http://schemas.android.com/apk/res/android'
ET.register_namespace('android',ns)
tree=ET.parse(p); root=tree.getroot(); key='{'+ns+'}name'
if not any(x.get(key)=='android.permission.INTERNET' for x in root.findall('uses-permission')):
    root.insert(0,ET.Element('uses-permission',{key:'android.permission.INTERNET'}))
root.find('application').set('{'+ns+'}label','TasteWiser')
tree.write(p,encoding='utf-8',xml_declaration=True)
