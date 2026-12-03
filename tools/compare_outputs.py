#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Compare regenerated outputs with the archived ones. Usage: compare_outputs.py ARCHIVED_DIR NEW_DIR

Policy: certificate.txt, extensions-certificate.txt, operator-grid-certificate.txt and band-test-certificate.txt must be
byte-identical. quadrature-output.txt must be byte-identical except the maximum-discrepancy value on line 2 (double-precision
quadrature; the value may differ between C libraries), which must stay below 1e-12. Exits 1 on any difference."""
import re
import sys
from pathlib import Path

EXACT = ['certificate.txt', 'extensions-certificate.txt', 'operator-grid-certificate.txt', 'band-test-certificate.txt']
old, new = Path(sys.argv[1]), Path(sys.argv[2])
bad = []
for name in EXACT:
    if (old / name).read_bytes() != (new / name).read_bytes():
        bad.append(name)
a = (old / 'quadrature-output.txt').read_text().splitlines()
b = (new / 'quadrature-output.txt').read_text().splitlines()
pat = re.compile(r'^30 convolution checks; maximum absolute discrepancy ([0-9.eE+-]+)\.$')
if len(a) != len(b) or a[0] != b[0] or a[2:] != b[2:]:
    bad.append('quadrature-output.txt (fixed lines)')
else:
    m = pat.match(b[1])
    if not pat.match(a[1]) or not m or not float(m.group(1)) < 1e-12:
        bad.append('quadrature-output.txt (discrepancy line)')
if bad:
    print('DIFFER:', ', '.join(bad))
    sys.exit(1)
print('ALL OUTPUTS AGREE (four byte-identical; quadrature discrepancy below 1e-12)')
