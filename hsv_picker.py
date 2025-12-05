import cv2
import numpy as np

# Variável global para armazenar o frame atual
current_frame = None
target_hsv = None


def on_mouse(event, x, y, flags, param):
    global current_frame, target_hsv

    if event == cv2.EVENT_LBUTTONDOWN:
        if current_frame is None:
            return

        # Garantir que o clique está dentro da imagem
        if y >= current_frame.shape[0] or x >= current_frame.shape[1]:
            return

        # Pega o pixel clicado
        pixel = current_frame[y, x]

        # Converte BGR → HSV
        hsv_pixel = cv2.cvtColor(np.uint8([[pixel]]), cv2.COLOR_BGR2HSV)[0][0]
        target_hsv = hsv_pixel

        print("Cor clicada (HSV):", target_hsv)


def main():
    global current_frame, target_hsv

    cap = cv2.VideoCapture(0)

    cv2.namedWindow("camera")
    cv2.setMouseCallback("camera", on_mouse)

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        current_frame = frame.copy()

        cv2.imshow("camera", frame)

        # Se ainda não clicou nenhuma cor, máscara é preta
        if target_hsv is None:
            mask = np.zeros(frame.shape[:2], dtype=np.uint8)
        else:
            h = int(target_hsv[0])
            s = int(target_hsv[1])
            v = int(target_hsv[2])

            lower = np.array([
                max(h - 15, 0),
                max(s - 40, 0),
                max(v - 40, 0)
            ], dtype=np.uint8)

            upper = np.array([
                min(h + 15, 179),
                min(s + 40, 255),
                min(v + 40, 255)
            ], dtype=np.uint8)

            mask = cv2.inRange(cv2.cvtColor(frame, cv2.COLOR_BGR2HSV), lower, upper)

        cv2.imshow("mask", mask)

        if cv2.waitKey(1) & 0xFF == 27:  # tecla ESC
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
