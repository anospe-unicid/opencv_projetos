"""
===========================================================
        UNIDADE III - DILATAÇÃO MORFOLÓGICA
   Dilatacao (Imagens: Original - Dilatacao)
===========================================================

Este script aplica a operação de DILATAÇÃO em uma imagem e
gera uma figura contendo a imagem original e a imagem
dilatada lado a lado, com título centralizado.

Autor: Antonio Osly Pereira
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

# 4) Aplicar a dilatação
dilatada = cv2.dilate(cinza, kernel, iterations=1)

# 5) Criar figura lado a lado com título
plt.figure(figsize=(12, 6))
plt.suptitle("Dilatacao (Imagens: Original - Dilatacao)", fontsize=16, fontweight='bold')

# Imagem original
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB))
plt.title("Original")
plt.axis("off")

# Imagem dilatada
plt.subplot(1, 2, 2)
plt.imshow(dilatada, cmap="gray")
plt.title("Dilatacao")
plt.axis("off")

# Salvar a figura completa
plt.savefig("comparacao_dilatacao.png", dpi=300, bbox_inches='tight')

print("Processo concluído com sucesso!")
print("Arquivo gerado: comparacao_dilatacao.png")