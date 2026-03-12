import tkinter as tk
from tkinter import Label, Button
import cv2
from PIL import Image, ImageTk


class FaceRecognitionGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition Demo")
        self.root.geometry("900x700")

        self.cap = None
        self.camera_on = False

        self.title_label = Label(
            root,
            text="Real-Time Face Recognition GUI",
            font=("Arial", 18, "bold")
        )
        self.title_label.pack(pady=10)

        self.video_label = Label(root)
        self.video_label.pack(pady=10)

        self.status_label = Label(
            root,
            text="Camera is OFF",
            font=("Arial", 12),
            fg="red"
        )
        self.status_label.pack(pady=5)

        self.start_button = Button(
            root,
            text="Start Camera",
            command=self.start_camera,
            width=20,
            height=2
        )
        self.start_button.pack(pady=5)

        self.stop_button = Button(
            root,
            text="Stop Camera",
            command=self.stop_camera,
            width=20,
            height=2
        )
        self.stop_button.pack(pady=5)

        self.exit_button = Button(
            root,
            text="Exit",
            command=self.close_app,
            width=20,
            height=2
        )
        self.exit_button.pack(pady=5)

    def start_camera(self):
        if not self.camera_on:
            self.cap = cv2.VideoCapture(0)
            self.camera_on = True
            self.status_label.config(text="Camera is ON", fg="green")
            self.update_frame()

    def update_frame(self):
        if self.camera_on and self.cap is not None:
            ret, frame = self.cap.read()

            if ret:
                frame = cv2.flip(frame, 1)

                # Temporary fake box so the GUI still looks like a demo shell
                cv2.rectangle(frame, (200, 100), (400, 300), (0, 255, 0), 2)
                cv2.putText(
                    frame,
                    "Face Area",
                    (200, 90),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_rgb = cv2.resize(frame_rgb, (700, 500))

                img = Image.fromarray(frame_rgb)
                imgtk = ImageTk.PhotoImage(image=img)

                self.video_label.imgtk = imgtk
                self.video_label.configure(image=imgtk)

            self.root.after(10, self.update_frame)

    def stop_camera(self):
        self.camera_on = False
        self.status_label.config(text="Camera is OFF", fg="red")

        if self.cap is not None:
            self.cap.release()
            self.cap = None

        self.video_label.configure(image="")
        self.video_label.imgtk = None

    def close_app(self):
        self.stop_camera()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = FaceRecognitionGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.close_app)
    root.mainloop()