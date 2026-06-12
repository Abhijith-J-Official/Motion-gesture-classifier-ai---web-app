# Motion Gesture Classifier AI 🚀

A real-time motion gesture recognition web application powered by **Edge AI**, **WebAssembly (WASM)**, and the **smartphone accelerometer**. The application runs entirely in the browser and classifies user gestures without sending any data to the cloud.

---

##  Features

- 📱 Uses the mobile phone's built-in accelerometer
- ⚡ Real-time gesture classification using Edge Impulse WASM
- 🔒 Fully on-device inference (No cloud processing)
- 📊 Live accelerometer visualization
- 🎯 Gesture prediction with confidence scores
- 📈 Real-time waveform display
- 💾 Record sensor data and export as CSV
- 🌙 Dark/Light theme support
- 🌐 Firebase Hosting deployment

---

##  Supported Gestures

- 😴 Idle
- 👋 Wave
- ⭕ Circle

---

##  Technology Stack

- HTML5
- CSS3
- JavaScript (ES6)
- Edge Impulse
- WebAssembly (WASM)
- Firebase Hosting
- DeviceMotion API
- W3C Generic Sensor API

---

##  Project Structure

```text
gesture-classifier-app/
│
├── public/
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   ├── run-impulse.js
│   ├── edge-impulse-standalone.js
│   └── edge-impulse-standalone.wasm
│
├── firebase.json
├── .firebaserc
└── README.md
```

---

##  How It Works

1. User grants motion sensor permission.
2. Accelerometer data is collected from the smartphone.
3. Sensor data is buffered and preprocessed.
4. The Edge Impulse WASM model performs inference locally.
5. Predicted gestures and confidence scores are displayed in real time.

---

##  Installation

### Clone the Repository

```bash
git clone https://github.com/Abhijith-J-Official/Motion-gesture-classifier-ai---web-app.git
cd Motion-gesture-classifier-ai---web-app
```

### Install Firebase CLI

```bash
npm install -g firebase-tools
```

### Login to Firebase

```bash
firebase login
```

### Deploy

```bash
firebase deploy
```

---

## Running Locally

Because motion sensors and WASM require a web server:

```bash
firebase serve
```

or

```bash
python -m http.server 8000
```

Open:

```text
http://localhost:8000
```

---

## Live Demo

https://motion-gesture-classifier-ai.web.app

---

##  Future Improvements

- Additional gesture classes
- Gyroscope integration
- Personalized model training
- Progressive Web App (PWA)
- Multi-sensor fusion
- Smart wearable integration

---

##  Applications

- Smart Home Control
- Touchless User Interfaces
- Robotics Control
- Accessibility Systems
- Gaming Interactions
- IoT Device Control

---

##  Author

**Abhijith J**  
B.Tech Electronics and Communication Engineering  
Government College of Engineering Kannur (GCEK)

---


⭐ If you found this project useful, consider giving the repository a star.
