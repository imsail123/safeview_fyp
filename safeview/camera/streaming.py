# camera/streaming.py
import cv2
from threading import Thread
import time

class VideoCamera:
    def __init__(self, rtsp_url):
        self.cap = cv2.VideoCapture(rtsp_url)
        self.ret, self.frame = self.cap.read()
        self.stopped = False

        # Keep a small delay to warm up the stream
        time.sleep(1)

        # Start background thread to read frames continuously
        Thread(target=self.update, args=(), daemon=True).start()

    def update(self):
        while not self.stopped:
            ret, frame = self.cap.read()
            if ret:
                self.ret = ret
                self.frame = frame

    def get_frame(self):
        return self.frame

    def stop(self):
        self.stopped = True
        self.cap.release()
