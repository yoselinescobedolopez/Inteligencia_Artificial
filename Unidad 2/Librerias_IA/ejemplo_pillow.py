from PIL import Image


imagen = Image.open("ojo.jpg")


imagen.show()

# convertir a escala de grises
imagen_gris = imagen.convert("L")


imagen_gris.save("ojo_gris.jpg")

# mostrar la imagen 
imagen_gris.show()