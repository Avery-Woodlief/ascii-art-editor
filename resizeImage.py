from PIL import Image

img = Image.open("icon.png")
img = img.resize((256, 256))
img.save("icon.png")
