import cv2
import numpy as np

# Carrega as imagens
img100 = cv2.imread("pet_jpg_100.jpg")
img50 = cv2.imread("pet_jpg_50.jpg")
img5 = cv2.imread("pet_jpg_5.jpg")

# Verifica se todas foram carregadas
if img100 is None or img50 is None or img5 is None:
    print("Erro: uma ou mais imagens JPG não foram encontradas.")
    exit()

# Redimensiona para garantir que todas tenham o mesmo tamanho
altura, largura = img100.shape[:2]
img50 = cv2.resize(img50, (largura, altura))
img5 = cv2.resize(img5, (largura, altura))

#Concatena horizontalmente
comparacao = np.hstack((img100, img50, img5))

# Redimensiona para caber na tela
comparacao_redimensionada = cv2.resize(comparacao, (1280, 720))

# Mostra a imagem concatenada
cv2.imshow("Comparação JPG (100% | 50% | 5%)", comparacao_redimensionada)
cv2.waitKey(0)
cv2.destroyAllWindows()