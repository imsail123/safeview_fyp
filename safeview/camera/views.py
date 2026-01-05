# camera/views.py
from django.http import StreamingHttpResponse
from django.contrib.auth.decorators import login_required
from .streaming import VideoCamera
from .models import CameraAccessLog
import cv2
from django.shortcuts import render, redirect


@login_required
def dashboard(request):
    if request.method == "POST":
        admin = request.POST.get("admin")
        password = request.POST.get("password")
        ip = request.POST.get("ip")
        port = request.POST.get("port")

        # Build RTSP URL
        rtsp = f"rtsp://{admin}:{password}@{ip}:{port}/live"

        # Save in session
        request.session["camera_url"] = rtsp

        return redirect("live_feed")

    return render(request, "accounts/dashboard.html")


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
    rtsp = request.session.get("camera_url")

    if not rtsp:
        return redirect("dashboard")

    camera = VideoCamera(rtsp)

    CameraAccessLog.objects.create(user=request.user, action="viewed")

    return StreamingHttpResponse(
        gen(camera),
        content_type='multipart/x-mixed-replace; boundary=frame'
    )

