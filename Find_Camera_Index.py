import cv2

# Prueba estas variantes una por una
cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)   # Windows - DirectShow
#cap = cv2.VideoCapture(1, cv2.CAP_MSMF)    # Windows - Media Foundation
#cap = cv2.VideoCapture(1)     