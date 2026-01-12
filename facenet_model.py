from keras_facenet import FaceNet
import cv2
import numpy as np
 
print('Model Loading....')
embedder = FaceNet()
Model = embedder.model
if Model:
    print('model loaded successfully')