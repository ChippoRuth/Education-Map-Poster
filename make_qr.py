# Make a QR code for wherever you host the interactive map.
# Install once:  pip install segno
# Run:           python make_qr.py https://YOUR-NAME.github.io/education-map/

import sys
import segno

url = sys.argv[1] if len(sys.argv) > 1 else "https://claude.ai/artifact/RcEpTueeX5kHM3pcQ3uVHB"
qr = segno.make(url, error="h")  # high error correction: still scans if slightly damaged
qr.save("qr_interactive_map.svg", scale=10, border=2, dark="#2B2B2B")  # vector, for the poster
qr.save("qr_interactive_map.png", scale=30, border=2, dark="#2B2B2B")  # high-resolution image
print("QR code saved for", url)
