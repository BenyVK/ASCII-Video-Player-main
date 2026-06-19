# 🎬 ASCII Video Player

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%2010%2B-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> Convert any video into a colorful, real-time **ASCII art animation** rendered directly in your terminal!

---

## ✨ Features

- 🎥 Plays any video file as ASCII characters in the console
- 🌈 Supports colored output (❤️ 💚 💙) via Windows CMD
- ⚡ Real-time frame rendering using OpenCV
- 🪶 Lightweight — only two dependencies

---

## ⚠️ Requirements

| Requirement | Details |
|---|---|
| **OS** | Windows 10 or Windows 11 |
| **Python** | 3.x ([Download here](https://python.org/)) |
| **Color support** | Windows 10+ CMD required for color rendering |

> **Note:** Windows versions below 10 do **not** support colored text in CMD. The player will still work, but without colors.

---

## 📦 Installation

**1. Clone the repository:**
```bash
git clone https://github.com/your-username/ASCII-Video-Player.git
cd ASCII-Video-Player
```

**2. Install dependencies:**
```bash
pip install opencv-python numpy
```

---

## 🚀 Usage

Run the player by passing your video file:

```bash
python ascii_system_videoVK.py
```

> Make sure your video file path is correctly set inside the script, or pass it as an argument depending on your version.

---

## 🛠️ How It Works

1. OpenCV reads the video frame by frame
2. Each frame is resized to fit your terminal window
3. Pixel brightness values are mapped to ASCII characters
4. Colors are extracted and applied using ANSI escape codes in CMD

---

## 📁 Project Structure

```
ASCII-Video-Player/
│
├── ascii_system_videoVK.py   # Main script
├── README.md                 # Project documentation
└── requirements.txt          # (optional) dependency list
```

---

## 👤 Author

Made with ❤️ by [Gharri Web](https://gharri.ir/)

---

## 📄 License

This project is open source. Feel free to use and modify it.