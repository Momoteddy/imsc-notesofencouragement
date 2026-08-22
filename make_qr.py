import qrcode
URL = "PASTE_YOUR_DEPLOYED_WEBPAGE_URL_HERE"
img = qrcode.make(URL)
img.save("exam_motivation_qr.png")
print("Saved exam_motivation_qr.png")
