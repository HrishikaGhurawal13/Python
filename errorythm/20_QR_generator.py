import qrcode

data = input("Enter Text or Link : ")

# data = https://web.whatsapp.com/

img = qrcode.make(data)

img.save("qr.png")

img.show()

print("✅ QR Code Generated !!!!")