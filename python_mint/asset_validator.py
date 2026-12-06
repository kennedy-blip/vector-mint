import re
import xml.etree.ElementTree as ET

def validate_svg(source):
    if not isinstance(source, str) or not source.strip():
        return {'ok': False, 'errors': ['SVG content is empty']}
    if re.search(r'<script|onload\\s*=|javascript:', source, re.I):
        return {'ok': False, 'errors': ['Potentially unsafe active content detected']}
    try:
        root = ET.fromstring(source)
    except ET.ParseError as exc:
        return {'ok': False, 'errors': [str(exc)]}
    if not root.tag.endswith('svg'):
        return {'ok': False, 'errors': ['Root element must be svg']}
    return {'ok': True, 'errors': [], 'elements': sum(1 for _ in root.iter())}
