# Virtual Drag and Drop - Computer Vision

This project demonstrates a **gesture-based drag and drop system** using **Computer Vision**. By tracking the user’s hand via a webcam, it allows a rectangle on the screen to move when the **index finger** touches it, simulating the effect of dragging and dropping without a mouse or touchscreen.

---

## 🚀 Features

* Real-time **hand and finger detection** using cvzone (based on MediaPipe).
* **Index finger as a control point** for interaction.
* Smooth **drag-and-drop effect** when the finger touches the rectangle.
* Completely **touchless interaction**, making it intuitive and hygienic.
* Easily extendable to support multiple objects, resizing, or gesture-based actions.

---

## 🛠️ Tech Stack

* **Python**
* **OpenCV** – for video processing.
* **cvzone (HandTrackingModule)** – for hand detection and tracking.
* **Mediapipe** – backend landmark detection.

---

## 📦 Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/virtual-drag-drop.git
   cd virtual-drag-drop
   ```

2. Install dependencies:

   ```bash
   pip install opencv-python cvzone mediapipe
   ```

3. Run the script:

   ```bash
   python drag_drop.py
   ```

---

## 🎮 How It Works

1. Start the program; the webcam feed will open.
2. Show your hand to the camera.
3. Move your **index finger** toward the rectangle box.
4. Once the fingertip “touches” the box, it will move with your finger.
5. Lift the finger to drop the box at the new location.

---

## 🌟 Future Improvements

* Support for multiple draggable objects.
* Gestures for **resize, rotate, and scale**.
* Integration with AR/VR systems.
* Touchless UI for accessibility applications.

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repo, create a new branch, and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

### 💡 Inspiration

This project explores **Human-Computer Interaction (HCI)** through **gesture recognition**. It highlights how computer vision can replace traditional input devices and enable more immersive, futuristic control systems.
