# 🌍 EVE - Earthwork Volume Estimation

EVE is a computer vision-based project designed to analyze drone footage of construction and earthwork sites. The system uses **YOLOv8 segmentation** to identify relevant earthwork regions from aerial video and provides a foundation for estimating excavation and earthwork volumes.

## 🚀 Features

- 🎥 Upload drone videos for analysis
- 🖼️ Extract and process video frames
- 🤖 Detect and segment earthwork regions using YOLOv8
- 📊 Visualize detection and segmentation results
- 🌐 Simple web interface for interacting with the system
- 🐳 Docker support for containerized deployment

## 🛠️ Tech Stack

- **Python**
- **YOLOv8**
- **Ultralytics**
- **OpenCV**
- **Flask**
- **HTML & CSS**
- **Docker**

## 📁 Project Structure

```text
EVE/
│
├── app/
│   ├── app.py
│   ├── static/
│   │   └── style.css
│   ├── templates/
│   │   └── index.html
│   └── uploads/
│
├── earthwork-volume-estimation/
│   ├── src/
│   │   ├── extract.py
│   │   ├── video.py
│   │   └── frames/
│   ├── README.md
│   └── video_config.json
│
├── dockerfile
├── requirements.txt
└── .gitignore
