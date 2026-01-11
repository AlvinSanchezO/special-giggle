import qrcode

textoalvin = input("Dime el texto para el QR alvin: ")
img = qrcode.make(textoalvin)

textoimg = input("Dime el nombre de la imagen para el QR alvin: ")
img.save(textoimg + ".png")