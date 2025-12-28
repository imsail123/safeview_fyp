# camera/views.py
from django.http import StreamingHttpResponse
from django.contrib.auth.decorators import login_required
from .streaming import VideoCamera
from .models import CameraAccessLog
import cv2

CAMERA_URL = "rtsp://admin:1234@192.168.0.101:8554/live"

# create camera instance once
camera = VideoCamera(CAMERA_URL)

def gen(camera_obj):
    while True:
        frame = camera_obj.get_frame()
        if frame is None:
            continue  # skip until a frame is ready

        # encode as JPEG
        ret, jpeg = cv2.imencode('.jpg', frame)
        if not ret:
            continue
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n')

@login_required
def live_feed(request):
    # log access
    CameraAccessLog.objects.create(user=request.user, action="viewed")
    return StreamingHttpResponse(
        gen(camera),
        content_type='multipart/x-mixed-replace; boundary=frame'
    )
