from pathlib import Path
import re
import zlib

pdf_path = Path('pdf-3.pdf')
if not pdf_path.exists():
    raise SystemExit('PDF not found')

data = pdf_path.read_bytes()
stream_pattern = re.compile(rb'stream\r?\n(.*?)\r?\nendstream', re.DOTALL)
unicode_map = {}
text_streams = []
for match in stream_pattern.finditer(data):
    stream = match.group(1)
    decompressed = None
    for offset in range(0, 6):
        try:
            decompressed = zlib.decompress(stream[offset:])
            break
        except Exception:
            continue
    if decompressed is None:
        continue
    text_streams.append(decompressed)
    try:
        text = decompressed.decode('latin1')
    except Exception:
        continue
    if 'beginbfchar' in text:
        for block in re.findall(r'beginbfchar(.*?)endbfchar', text, re.S):
            for line in block.strip().splitlines():
                parts = line.strip().split()
                if len(parts) >= 2 and parts[0].startswith('<') and parts[1].startswith('<'):
                    src = parts[0].strip('<>').upper()
                    dst = parts[1].strip('<>')
                    try:
                        unicode_map[src] = bytes.fromhex(dst).decode('utf-16-be')
                    except Exception:
                        unicode_map[src] = bytes.fromhex(dst).decode('latin1', errors='ignore')
    if 'beginbfrange' in text:
        for block in re.findall(r'beginbfrange(.*?)endbfrange', text, re.S):
            for line in block.strip().splitlines():
                parts = line.strip().split()
                if len(parts) >= 3 and parts[0].startswith('<'):
                    start = int(parts[0].strip('<>'), 16)
                    end = int(parts[1].strip('<>'), 16)
                    dst = parts[2]
                    if dst.startswith('<'):
                        value = dst.strip('<>')
                        for codepoint in range(start, end + 1):
                            key = f"{codepoint:04X}"
                            try:
                                unicode_map[key] = bytes.fromhex(value).decode('utf-16-be')
                            except Exception:
                                unicode_map[key] = bytes.fromhex(value).decode('latin1', errors='ignore')
                    elif dst.startswith('['):
                        hex_values = re.findall(r'<(.*?)>', dst)
                        for codepoint, hex_val in zip(range(start, end + 1), hex_values):
                            key = f"{codepoint:04X}"
                            try:
                                unicode_map[key] = bytes.fromhex(hex_val).decode('utf-16-be')
                            except Exception:
                                unicode_map[key] = bytes.fromhex(hex_val).decode('latin1', errors='ignore')

print('Unicode map size', len(unicode_map))

count = 0
for decompressed in text_streams:
    arrays = re.findall(rb'\[(.*?)\]\s*TJ', decompressed, re.S)
    if not arrays:
        continue
    for array in arrays:
        tokens = re.findall(rb'<([0-9A-Fa-f]+)>|(-?\d+)', array)
        parts = []
        for hex_token, number in tokens:
            if hex_token:
                key = hex_token.decode().upper()
                parts.append(unicode_map.get(key, '?'))
            else:
                parts.append(' ')
        text_line = ''.join(parts)
        if text_line.strip():
            print(text_line)
            count += 1
        if count >= 200:
            raise SystemExit
