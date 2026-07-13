import cv2
import time

cam = cv2.VideoCapture(0)
time.sleep(1)
ret, frame = cam.read()
cam.release()

if ret:
    cv2.imwrite("test.jpg", frame)
    print("✅ Foto de prueba guardada como test.jpg")
else:
    print("❌ No se pudo acceder a la cámara")