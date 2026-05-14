import qrcode

url = "http://kathir-portfolio-s3-bucket.s3-website-ap-southeast-1.amazonaws.com/"

qr = qrcode.make(url)
qr.save("C:/Users/dgr_r/Documents/qrcode.png")
print("QR code saved as:")
