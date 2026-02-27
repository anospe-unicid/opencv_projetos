import cv2
import os

arquivo_original = "pet_original.jpg"

# Carrega a imagem original
img = cv2.imread(arquivo_original)

if img is None:
    print(f"Erro: a imagem {arquivo_original} não foi encontrada.")
    exit()

# Tamanho da imagem original
tamanho_original = os.path.getsize(arquivo_original) / 1024
print(f"Tamanho da imagem original ({arquivo_original}): {tamanho_original:.2f} KB")

# Salva a imagem em JPG com 50% de qualidade
saida = "pet_jpg_50.jpg"
cv2.imwrite(saida, img, [int(cv2.IMWRITE_JPEG_QUALITY), 50])

# Tamanho da imagem comprimida
tamanho_jpg = os.path.getsize(saida) / 1024
print(f"Tamanho da imagem JPG (50% qualidade): {tamanho_jpg:.2f} KB")