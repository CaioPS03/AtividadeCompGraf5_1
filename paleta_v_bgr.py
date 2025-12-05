# arquivo: paleta_v_bgr.py
import cv2
import numpy as np

def bgr_from_hex(hex_str):
    h = hex_str.lstrip('#')
    if len(h) != 6:
        raise ValueError("Hex deve ter 6 dígitos: #RRGGBB")
    r = int(h[0:2], 16)
    g = int(h[2:4], 16)
    b = int(h[4:6], 16)
    return (b, g, r)

def gerar_paleta_vertical(base_bgr, n=5, v_min=50, v_max=255, largura=200, altura_total=500, salvar=None):
    # base_bgr: tupla (B,G,R) com valores 0-255
    # cria uma imagem vertical com n faixas
    altura_por_faixa = altura_total // n
    img = np.zeros((altura_por_faixa * n, largura, 3), dtype=np.uint8)

    # converte BGR->HSV (cv2 usa BGR)
    bgr_pixel = np.uint8([[list(base_bgr)]])  # shape (1,1,3)
    hsv_pixel = cv2.cvtColor(bgr_pixel, cv2.COLOR_BGR2HSV)[0,0]  # H,S,V

    h, s, _ = int(hsv_pixel[0]), int(hsv_pixel[1]), int(hsv_pixel[2])

    vs = np.linspace(v_min, v_max, n).astype(int)

    for i, v in enumerate(vs):
        hsv = np.uint8([[[h, s, int(v)]]])
        bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)[0,0].tolist()
        y0 = i * altura_por_faixa
        y1 = y0 + altura_por_faixa
        img[y0:y1, :, :] = bgr  # preenche a faixa com a cor convertida

        # escreve texto com o valor V (opcional)
        cv2.putText(img, f"V={v}", (10, y0 + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 1, cv2.LINE_AA)

    if salvar:
        cv2.imwrite(salvar, img)
    return img

def main():
    print("Gerador de paleta — informe cor base em BGR ou hex (#RRGGBB)")
    entrada = input("Ex.: '10 100 200' ou '#3F7AC9' (enter para padrão azul): ").strip()
    if entrada == "":
        base_bgr = (255, 0, 0)  # vermelho por padrão (BGR!)
    elif entrada.startswith('#'):
        base_bgr = bgr_from_hex(entrada)
    else:
        parts = entrada.split()
        if len(parts) != 3:
            print("Entrada inválida. Usando padrão.")
            base_bgr = (255, 0, 0)
        else:
            base_bgr = tuple(int(x) for x in parts)

    img = gerar_paleta_vertical(base_bgr, n=5, v_min=50, v_max=255, largura=200, altura_total=500, salvar="paleta.png")
    cv2.imshow("Paleta - variação de V (HSV)", img)
    print("Paleta gerada e salva como paleta.png. Pressione qualquer tecla na janela para sair.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
