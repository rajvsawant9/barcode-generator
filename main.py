import barcode #main library 
from barcode.writer import ImageWriter #enable saving the barcode in png image format 
from PIL import Image as PILImage #Used to open and show the image using Pillow
                                    # We alias it as 'PILImage' to avoid confusion

#define the function to generate barcode
def generate_barcode(data):
    BarcodeClass = barcode.get_barcode_class('code128') #get barcode class for code128 for common barcode format
    code = BarcodeClass(data, writer=ImageWriter()) #create and object and pass data , imagewriter to create an image file
    barcode_filename = code.save("barcode") #save the barcode image file as barcode png and return the file name
    return barcode_filename 

data = '1234-5678-9102' # input that u want to enter as barcode 
barcode_filename = generate_barcode(data) #generate the barcode and save 

print("BARCODE GENERATED:", barcode_filename)

# Show the image (opens in default viewer)
img = PILImage.open(barcode_filename) #open the generated image barcode
img.show() #show the image with the system default viewer
