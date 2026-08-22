# Exam Motivation QR setup

## 1. Deploy the webpage
Upload `index.html` to a static hosting service such as GitHub Pages or Netlify.

## 2. Copy the public webpage URL
For example: https://your-site.example/

## 3. Generate the QR code
Open `make_qr.py`, replace:
PASTE_YOUR_DEPLOYED_WEBPAGE_URL_HERE
with your public URL, then run:
python make_qr.py

The resulting `exam_motivation_qr.png` is suitable for placing in Canva or another poster/design tool.

## Important
Do not generate the final QR until you have the public webpage URL, because the QR code encodes that URL.
