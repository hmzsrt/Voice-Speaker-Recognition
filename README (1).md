# Voice Biometric Identification System

A Python desktop application for **speaker identification using voice biometrics**. The application records a short voice sample, extracts acoustic features, creates a numerical voiceprint, and compares it with enrolled speaker profiles using cosine similarity.

This README and the dependency list describe the implementation in `voicemeter.py`.

## Features

- Record a 4-second voice sample through the default microphone.
- Enroll a speaker using their name.
- Extract a voiceprint using:
  - 20 MFCC coefficients
  - Mean and standard deviation of the MFCC coefficients
  - Mean spectral centroid
  - Mean spectral rolloff
- Normalize the voiceprint to unit length.
- Compare a new voiceprint against enrolled profiles using cosine similarity.
- Accept the best match when its similarity score is **0.80 (80%) or higher**.
- Display `Unknown Speaker` when the highest score is below the threshold.
- Provide a graphical interface using Tkinter.
- Run enrollment and identification tasks in background threads so the interface remains responsive.

## How it works

1. **Record audio:** capture 4 seconds of mono audio at 22,050 Hz.
2. **Extract features:** use Librosa to calculate 20 MFCC coefficients, spectral centroid, and spectral rolloff.
3. **Build voiceprint:** calculate the mean and standard deviation of MFCCs, plus the mean centroid and rolloff values.
4. **Normalize:** scale the combined feature vector to unit length.
5. **Compare:** use cosine similarity to compare the new voiceprint with each enrolled speaker.
6. **Make a decision:** accept the highest-scoring speaker if the score is at least 0.80; otherwise show `Unknown Speaker`.

## Project structure

```text
speaker-recognition-mfcc/
├── voicemeter.py
├── README.md
├── requirements.txt
└── .gitignore
```

If you keep the Python file under a different name, replace `voicemeter.py` in the run command below with your filename.

## Requirements

- Python 3.9 or newer
- A working microphone
- Microphone access permission from your operating system

Python packages:
- NumPy
- SoundDevice
- Librosa
- scikit-learn

Tkinter is used for the graphical interface. It is included with many standard Python installations and is **not installed through `requirements.txt`**. On some Linux distributions, install the operating-system package for Tkinter separately (commonly `python3-tk`).

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/speaker-recognition-mfcc.git
cd speaker-recognition-mfcc
```

### 2. Create a virtual environment

**Windows (PowerShell):**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the application

```bash
python voicemeter.py
```

The application window provides two main actions:

- **Record & Enroll:** enter a speaker name and record their voice to create an in-memory profile.
- **Record & Identify Me:** record a new sample and compare it with the profiles enrolled during the current run.

## Configuration

The current values are defined directly in `voicemeter.py`.

| Setting | Value | Purpose |
|---|---:|---|
| Sample rate | 22,050 Hz | Audio sampling frequency |
| Recording duration | 4 seconds | Length of each recording |
| MFCC count | 20 | Number of MFCC coefficients |
| Similarity threshold | 0.80 | Minimum score to accept a speaker match |

The script uses Librosa's default MFCC and spectral-feature parameters; it does not explicitly configure frame size or hop length.

## Technologies used

| Technology | Role |
|---|---|
| Python | Main programming language |
| Tkinter / ttk | Desktop graphical interface |
| SoundDevice | Microphone audio recording |
| Librosa | MFCC and spectral feature extraction |
| NumPy | Numerical calculations and feature vectors |
| scikit-learn | Cosine similarity comparison |
| threading | Run recording and processing in background threads |

## Important limitations

- **Profiles are temporary:** enrolled speaker voiceprints are stored in a Python dictionary in memory. They are lost when the application closes. The current script does not save profiles to a file or database.
- **Not a production biometric system:** MFCC summary features and a fixed cosine threshold are an educational baseline, not proof of identity.
- **Similarity is not probability:** the percentage shown by the interface is the cosine similarity multiplied by 100. It is not a calibrated probability of correct identification.
- **Recording conditions matter:** microphone quality, background noise, distance, speaking style, and room acoustics can affect results.
- **No anti-spoofing:** the application does not detect replayed or synthetic voices and should not be used as secure authentication.
- **Threshold needs evaluation:** the 0.80 threshold is the value implemented in the script. A real deployment would need representative test data to evaluate and tune it.

## Privacy and consent

Voiceprints are biometric information. Obtain informed consent before recording or enrolling anyone. The current implementation keeps voiceprints in memory while the program is running; do not extend it to persistent storage or share biometric data without appropriate safeguards and consent.

## Troubleshooting

**No microphone input**
- Check that the microphone is connected and selected as the default input device.
- Allow microphone access in your operating-system privacy settings.
- List available audio devices:

```bash
python -c "import sounddevice as sd; print(sd.query_devices())"
```

**Tkinter import error**
- Install the Tkinter package provided by your operating system. On Debian/Ubuntu-based Linux distributions, this is commonly:

```bash
sudo apt install python3-tk
```

**Package installation problems**
- Confirm that your virtual environment is activated.
- Use a supported Python version and upgrade pip:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## License

Choose and add a license file before publishing if you want others to reuse, modify, or distribute this project.
