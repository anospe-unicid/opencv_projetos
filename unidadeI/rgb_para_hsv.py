import colorsys

def rgb_para_hsv(r, g, b):
    # Normalização dos valores RGB para o intervalo 0–1
    R = r / 255.0
    G = g / 255.0
    B = b / 255.0

    # Conversão usando a biblioteca colorsys
    h, s, v = colorsys.rgb_to_hsv(R, G, B)

    # Ajustes finais:
    # h em graus (0–360), s e v em porcentagem (0–100)
    return h * 360, s * 100, v * 100


if __name__ == "__main__":
    # Exemplo usado na teoria
    r, g, b = 70, 255, 10
    h, s, v = rgb_para_hsv(r, g, b)

    print(f"RGB({r}, {g}, {b}) -> H={h:.1f}°, S={s:.1f}%, V={v:.1f}%")