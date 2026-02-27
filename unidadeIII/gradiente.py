"""
===========================================================
        UNIDADE III - GRADIENTE MORFOLÓGICO
   Gradiente (Imagens: Original - Gradiente)
===========================================================

O gradiente morfológico é definido como:
    Gradiente = Dilatação - Erosão

Ele realça as bordas dos objetos, destacando transições
de intensidade de forma suave e robusta.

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

# 4) Aplicar o gradiente morfológico
gradiente = cv2.morphologyEx(cinza, cv2.MORPH_GRADIENT, kernel)

# 5) Criar figura lado a lado com título
plt.figure(figsize=(12, 6))
plt.suptitle("Gradiente (Imagens: Original - Gradiente)", fontsize=16, fontweight='bold')

# Imagem original
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB))
plt.title("Original")
plt.axis("off")

# Imagem do gradiente
plt.subplot(1, 2, 2)
plt.imshow(gradiente, cmap="gray")
plt.title("Gradiente")
plt.axis("off")

# Salvar a figura completa
plt.savefig("comparacao_gradiente.png", dpi=300, bbox_inches='tight')

print("Processo concluído com sucesso!")
print("Arquivo gerado: comparacao_gradiente.png")