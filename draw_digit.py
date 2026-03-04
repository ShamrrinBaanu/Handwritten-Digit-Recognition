import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Load trained model
model = load_model("mnist_model.h5")

# Create blank canvas
canvas = np.zeros((500, 500), dtype="uint8")
drawing = False

def draw(event, x, y, flags, param):
    global drawing
    
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            cv2.circle(canvas, (x, y), 15, (255), -1)
            
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False

cv2.namedWindow("Draw Digit")
cv2.setMouseCallback("Draw Digit", draw)

print("Draw digit with mouse")
print("Press S to predict")
print("Press C to clear")
print("Press ESC to exit")

while True:
    cv2.imshow("Draw Digit", canvas)
    key = cv2.waitKey(1)

    if key == ord('s'):
        img = cv2.resize(canvas, (28, 28))
        img = img / 255.0
        img = img.reshape(1, 28, 28, 1)

        prediction = model.predict(img)
        digit = np.argmax(prediction)

        print("Predicted Digit:", digit)

    elif key == ord('c'):
        canvas[:] = 0

    elif key == 27:
        break

cv2.destroyAllWindows()