"""
===========================================================
        UNIDADE III - BLACK-HAT MORFOLÓGICO
   Black-Hat (Imagens: Original - Black-Hat)
===========================================================

O Black-Hat é definido como:
    Black-Hat = Fechamento - Imagem Original

Ele realça detalhes escuros menores que o elemento estruturante,
destacando pequenas sombras e regiões escuras sutis.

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

# 4) Aplicar o Black-Hat
blackhat = cv2.morphologyEx(cinza, cv2.MORPH_BLACKHAT, kernel)

# 5) Criar figura lado a lado com título
plt.figure(figsize=(12, 6))
plt.suptitle("Black-Hat (Imagens: Original - Black-Hat)", fontsize=16, fontweight='bold')

# Imagem original
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB))
plt.title("Original")
plt.axis("off")

# Imagem Black-Hat
plt.subplot(1, 2, 2)
plt.imshow(blackhat, cmap="gray")
plt.title("Black-Hat")
plt.axis("off")

# Salvar a figura completa
plt.savefig("comparacao_blackhat.png", dpi=300, bbox_inches='tight')

print("Processo concluído com sucesso!")
print("Arquivo gerado: comparacao_blackhat.png")