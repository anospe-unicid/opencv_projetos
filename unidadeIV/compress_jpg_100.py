import cv2
import os

# Nome da imagem original
arquivo_original = "pet_original.jpg"

# Carrega a imagem original
img = cv2.imread(arquivo_original)

# Verifica se a imagem foi carregada corretamente
if img is None:
    print(f"Erro: a imagem {arquivo_original} não foi encontrada na pasta.")
    exit()

# Mostra o tamanho original
tamanho_original = os.path.getsize(arquivo_original) / 1024
print(f"Tamanho da imagem original ({arquivo_original}): {tamanho_original:.2f} KB")

# Salva a imagem em JPG com 100% de qualidade
saida = "pet_jpg_100.jpg"
cv2.imwrite(saida, img, [int(cv2.IMWRITE_JPEG_QUALITY), 100])

# Mostra o tamanho comprimido
tamanho_jpg = os.path.getsize(saida) / 1024
print(f"Tamanho da imagem JPG (100% qualidade): {tamanho_jpg:.2f} KB")