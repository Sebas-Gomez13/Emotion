import cv2

print("Analizando todas las cámaras disponibles...\n")

for index in [0, 1, 2]:
    print(f"--- Índice {index} ---")
    
    # Prueba con DirectShow
    cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)
    
    if cap.isOpened():
        print(f"Estado: Abierta")
        
        # Intenta capturar un frame
        ret, frame = cap.read()
        
        if ret:
            print(f"Frame capturado: {frame.shape[1]}x{frame.shape[0]}")
            print(f"Tipo de dato: {frame.dtype}")
        else:
            print("Frame: No se pudo capturar")
        
        # Obtiene propiedades
        prop_names = {
            cv2.CAP_PROP_FPS: "FPS",
            cv2.CAP_PROP_FRAME_WIDTH: "Ancho",
            cv2.CAP_PROP_FRAME_HEIGHT: "Alto",
            cv2.CAP_PROP_FOURCC: "Codec",
        }
        
        for prop, name in prop_names.items():
            value = cap.get(prop)
            print(f"{name}: {value}")
        
        cap.release()
    else:
        print(f"Estado: No se pudo abrir")
    
    print()

print("\nBasándote en las propiedades, identifica droidcam por su resolución o FPS")
