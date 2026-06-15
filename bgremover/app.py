#Import libraries
from rembg import remove
from PIL import Image, ImageFilter

#Load an Original Image
print("Loading image...")
input_image = Image.open("earning.png")

#Let AI remove the image background
print("Removing Background...")
product = remove(input_image)
print("Done!")

#Save the image with no background
product.save("earning2.png")