from django.http import StreamingHttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .streaming import VideoCamera
from .models import CameraAccessLog, Camera
import cv2

# 🔥 global camera object
camera = None


@login_required
def dashboard(request):
    if request.method == "POST":
        admin = request.POST.get("admin")
        password = request.POST.get("password")
        ip = request.POST.get("ip")
        port = request.POST.get("port")

        # Save to database
        Camera.objects.create(
            admin=admin,
            password=password,
            ip=ip,
            port=port
        )

        # Build RTSP
        rtsp = f"rtsp://{admin}:{password}@{ip}:{port}/live"
        print("RTSP:", rtsp)   # debug

        # Save RTSP in session
        request.session["camera_url"] = rtsp

        return redirect("live_page")

    return render(request, "accounts/dashboard.html")


def gen(camera_obj):
    while True:
        frame = camera_obj.get_frame()
        if frame is None:
            continue

        ret, jpeg = cv2.imencode('.jpg', frame)
        if not ret:
            continue

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' +
               jpeg.tobytes() + b'\r\n')


@login_required
def live_feed(request):
    global camera

    rtsp = request.session.get("camera_url")
    if not rtsp:
        return redirect("dashboard")

    # 🔥 open camera ONLY ONCE
    if camera is None:
        camera = VideoCamera(rtsp)

    CameraAccessLog.objects.create(user=request.user, action="viewed")

    return StreamingHttpResponse(
        gen(camera),
        content_type="multipart/x-mixed-replace; boundary=frame"
    )


@login_required
def stop_camera(request):
    global camera

    if camera:
        camera.stop()
        camera = None

    request.session.pop("camera_url", None)

    return redirect("dashboard")

@login_required
def live_page(request):
    if not request.session.get("camera_url"):
        return redirect("dashboard")

    return render(request, "camera\live.html")
