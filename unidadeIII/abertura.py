"""
===========================================================
        UNIDADE III - ABERTURA MORFOLÓGICA
   Abertura (Imagens: Original - Abertura)
===========================================================

Este script aplica a operação de ABERTURA em uma imagem,
que consiste em EROSÃO seguida de DILATAÇÃO. O objetivo é
remover pequenos ruídos preservando a forma geral dos objetos.

Autor: Antonio
Data: 2026
===========================================================
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1) Carregar a imagem base
imagem = cv2.imread("imagem_base.png")

# Verificação de segurança
if imagem is None:
    print("Erro: imagem_base.png não encontrada na pasta unidadeIII.")
    exit()

# 2) Converter para escala de cinza
cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

# 3) Criar o kernel (elemento estruturante)
kernel = np.ones((5, 5), np.uint8)

# 4) Aplicar a operação de abertura (erosão + dilatação)
abertura = cv2.morphologyEx(cinza, cv2.MORPH_OPEN, kernel)

# 5) Criar figura lado a lado com título
plt.figure(figsize=(12, 6))
plt.suptitle("Abertura (Imagens: Original - Abertura)", fontsize=16, fontweight='bold')

# Imagem original
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB))
plt.title("Original")
plt.axis("off")

# Imagem após abertura
plt.subplot(1, 2, 2)
plt.imshow(abertura, cmap="gray")
plt.title("Abertura")
plt.axis("off")

# Salvar a figura completa
plt.savefig("comparacao_abertura.png", dpi=300, bbox_inches='tight')

print("Processo concluído com sucesso!")
print("Arquivo gerado: comparacao_abertura.png")


