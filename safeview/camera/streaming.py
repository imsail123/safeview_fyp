import cv2

class VideoCamera:
    def __init__(self, url):
        self.video = cv2.VideoCapture(url, cv2.CAP_FFMPEG)

    def get_frame(self):
        success, frame = self.video.read()
        if not success:
            return None
        return frame

    def stop(self):
        if self.video.isOpened():
            self.video.release()
