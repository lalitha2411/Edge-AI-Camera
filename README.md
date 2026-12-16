# Edge AI Camera
Person, cat and dog detection with YOLOv9t. Images and results stay on the device.

## Windows (VS Code terminal, inside this folder)
Install 64-bit Python 3.11 or 3.12 from python.org and tick "Add to PATH".

    python -m venv venv
    venv\Scripts\python -m pip install -r requirements.txt
    venv\Scripts\python -m streamlit run app.py

Open http://localhost:8501. The first detection downloads models/yolov9t.pt (needs internet once).

## Raspberry Pi 5 (64-bit Raspberry Pi OS)
Connect the camera with the Pi powered off. Copy the project folder without `venv`, including models/yolov9t.pt.

    sudo apt update && sudo apt install -y python3-picamera2 python3-venv
    rpicam-hello
    python3 -m venv --system-site-packages venv
    source venv/bin/activate
    pip install -r requirements.txt
    python -m streamlit run app.py

Open the browser on the Pi itself. The app listens on localhost only because it has no login.

## Test checklist (record Pass or Fail)
1. Upload a person, a cat, a dog, a group, and a scene with none of them.
2. Upload a video (AVI, MP4, MOV).
3. Start the camera, confirm images are saved, then press Stop.
4. Search today's date: all of today's images appear with boxes.
5. Search a date with nothing stored: "No images found for the selected date."
6. Restart the app and repeat step 4.
7. Run `python -m pytest`.
8. On the Pi, note FPS, inference time, CPU and RAM from the Live Camera page.

## Troubleshooting
- "numpy.dtype size changed" on the Pi: `pip install "numpy<2"`
- Webcam not available: close other camera apps and check Windows camera privacy settings.
- Camera not found on the Pi: check the ribbon cable and run `rpicam-hello`.
- Other errors: see logs/app.log.
- The processed video may not play in a browser; download it and open it in VLC.
