import colorsys

def hsv_para_rgb(h, s, v):
    # Normalização
    H = h / 360.0
    S = s / 100.0
    V = v / 100.0

    # Conversão usando colorsys
    r, g, b = colorsys.hsv_to_rgb(H, S, V)

    # Ajuste final para 0–255
    return int(round(r * 255)), int(round(g * 255)), int(round(b * 255))


if __name__ == "__main__":
    # Exemplo da teoria
    h, s, v = 105.6, 96.1, 100.0
    r, g, b = hsv_para_rgb(h, s, v)

    print(f"HSV({h:.1f}°, {s:.1f}%, {v:.1f}%) -> RGB({r}, {g}, {b})")