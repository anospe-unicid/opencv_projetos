"""
===========================================================
        UNIDADE III - FECHAMENTO MORFOLÓGICO
   Fechamento (Imagens: Original - Fechamento)
===========================================================

Este script aplica a operação de FECHAMENTO em uma imagem,
que consiste em DILATAÇÃO seguida de EROSÃO. O objetivo é
preencher pequenos buracos e suavizar falhas internas.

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

# 4) Aplicar a operação de fechamento (dilatação + erosão)
fechamento = cv2.morphologyEx(cinza, cv2.MORPH_CLOSE, kernel)

# 5) Criar figura lado a lado com título
plt.figure(figsize=(12, 6))
plt.suptitle("Fechamento (Imagens: Original - Fechamento)", fontsize=16, fontweight='bold')

# Imagem original
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB))
plt.title("Original")
plt.axis("off")

# Imagem após fechamento
plt.subplot(1, 2, 2)
plt.imshow(fechamento, cmap="gray")
plt.title("Fechamento")
plt.axis("off")

# Salvar a figura completa
plt.savefig("comparacao_fechamento.png", dpi=300, bbox_inches='tight')

print("Processo concluído com sucesso!")
print("Arquivo gerado: comparacao_fechamento.png")