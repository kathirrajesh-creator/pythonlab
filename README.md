# 🐍 Python Lab

A collection of fun and practical Python mini-projects covering API integration, file processing, text-to-speech, QR code generation, and interactive quizzes.

---

## 📁 Projects

### 1. `weatherAPI.py` — Live Weather Checker
Fetches real-time weather data for Singapore using the [Open-Meteo](https://open-meteo.com/) API (no API key required).

**What it does:**
- Resolves the city name to coordinates via the Open-Meteo Geocoding API
- Retrieves current temperature, wind speed, wind direction, and weather code
- Prints a formatted weather summary to the console

**Libraries:** `requests`

---

### 2. `audiobook.py` — PDF to Audiobook Converter
Converts any PDF file into an MP3 audio file using text-to-speech.

**What it does:**
- Prompts the user for a PDF filename (with error handling for missing files)
- Extracts text from all pages of the PDF
- Saves the spoken output as an `.mp3` file using the system's TTS engine

**Libraries:** `PyPDF2`, `pyttsx3`

---

### 3. `catfacts.py` — Random Cat Facts Fetcher
Retrieves a user-specified number of random cat facts from the [Cat Facts API](https://catfact.ninja/).

**What it does:**
- Asks the user how many facts they want
- Makes repeated API calls and prints each fact

**Libraries:** `requests`

---

### 4. `qrgenerator.py` — QR Code Generator
Generates a QR code image for a given URL and saves it as a PNG file.

**What it does:**
- Encodes a URL into a QR code
- Saves the output image to a specified path

**Libraries:** `qrcode`

---

### 5. `Quiz.py` — Python Math Quiz
An interactive multiple-choice quiz that tests knowledge of Python's operator precedence.

**What it does:**
- Presents 4 questions about arithmetic expressions
- Accepts user answers and checks them against the correct values
- Displays a final score at the end

**Libraries:** None (pure Python)

---

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- pip

### Installation

Clone the repository:
```bash
git clone https://github.com/kathirrajesh-creator/pythonlab.git
cd pythonlab
```

Install dependencies:
```bash
pip install requests PyPDF2 pyttsx3 qrcode[pil]
```

### Running a Script

```bash
python weatherAPI.py
python catfacts.py
python Quiz.py
python audiobook.py
python qrgenerator.py
```

> **Note:** `audiobook.py` requires a PDF file in the same directory. `qrgenerator.py` has a hardcoded output path — update the save path in the script before running.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| `requests` | HTTP API calls |
| `PyPDF2` | PDF text extraction |
| `pyttsx3` | Text-to-speech engine |
| `qrcode` | QR code image generation |
| Open-Meteo API | Free weather data (no key needed) |
| Cat Facts API | Random cat facts |

---

## 👤 Author

**Kathirrajesh** — [GitHub Profile](https://github.com/kathirrajesh-creator)

---

