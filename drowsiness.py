import cv2
import tensorflow as tf
import numpy as np

model = tf.keras.models.load_model('drowsiness_model_v2.h5')

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    face = cv2.resize(frame, (224,224))
    face = np.expand_dims(face/255.0, axis=0)
    prediction = model.predict(face)

    if prediction[0][0] > 0.5:
        label = "Drowsy"
        color = (0,0,255)

    else:
        label="Awake"
        color = (0,255,0)

    cv2.putText(frame,label,(50,50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
    cv2.imshow("Drive Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()



