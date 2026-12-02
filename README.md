# Speaker Recognition System using MFCC and Cosine Similarity

A desktop speaker-identification application built with Python. It records a short voice sample, extracts MFCC (Mel-Frequency Cepstral Coefficient) features, stores a numerical voice profile, and compares new recordings with enrolled profiles using cosine similarity.

> This repository implements the workflow and the 80% decision threshold described in the accompanying project presentation. It is an educational baseline, not a production-grade biometric authentication system.

## Features

- Record audio from the default microphone.
- Enroll speakers and save their voice profiles locally.
- Extract MFCC features with `librosa`.
- Represent each recording as a fixed-length vector using the mean and standard deviation of its MFCCs.
- Compare a new recording with stored profiles using cosine similarity.
- Display the highest-scoring speaker or `Unknown Speaker`.
- Configurable decision threshold (default: `0.80`).
- Simple desktop interface built with Tkinter.

## How identification works

1. Record a new voice sample.
2. Extract MFCC features from the audio.
3. Calculate a numerical voiceprint from the MFCC statistics.
4. Compare the voiceprint with every stored profile using cosine similarity.
5. Select the highest score.
6. If the highest score is at least `0.80`, accept the match; otherwise return `Unknown Speaker`.

The presentation uses these example results to explain the decision:
- `0.92`: accepted
- `0.80`: threshold
- `0.61`: unknown

The confidence percentage displayed by this application is `similarity score × 100`. It is a similarity-based score, **not a calibrated probability** that the identity is correct.

## Project structure

```text
speaker-recognition-mfcc/
├── speaker_recognition/
│   ├── __init__.py
│   ├── audio.py
│   ├── features.py
│   ├── matcher.py
│   ├── storage.py
│   └── gui.py
├── tests/
│   └── test_features.py
├── data/
│   └── profiles.json        # created automatically
├── .gitignore
├── LICENSE
├── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or newer
- A working microphone
- Windows, macOS, or Linux
- Tkinter (usually included with standard Python installations; on some Linux distributions it must be installed separately)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/speaker-recognition-mfcc.git
cd speaker-recognition-mfcc
```

### 2. Create and activate a virtual environment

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

If `sounddevice` cannot find an audio device, install or configure the appropriate audio backend for your operating system and check microphone permissions.

## Run the application

```bash
python main.py
```

Enter a speaker name and choose **Enroll Speaker** to create a profile. Choose **Identify Speaker** to record a new sample and compare it with the saved profiles.

## Configuration

The default settings are defined in `speaker_recognition/features.py` and `speaker_recognition/matcher.py`.

| Setting | Default | Description |
|---|---:|---|
| Sample rate | 22,050 Hz | Audio sampling frequency |
| Recording duration | 5 seconds | Length of each recording |
| MFCC coefficients | 13 | Number of MFCC coefficients |
| Frame length (`n_fft`) | 2048 samples | FFT window size |
| Hop length | 512 samples | Samples between analysis frames |
| Decision threshold | 0.80 | Minimum similarity score to accept a match |

The presentation specifies a sample rate of 22,050 Hz and describes framing, windowing, FFT, and MFCC extraction. The frame and hop values above are implementation defaults selected for this codebase.

## Technologies

- **Python** — application language
- **SoundDevice** — microphone recording
- **Librosa** — audio processing and MFCC extraction
- **NumPy** — numerical arrays and feature statistics
- **scikit-learn** — cosine similarity
- **Tkinter / ttk** — graphical user interface

SpeechBrain and PyAudioAnalysis are mentioned in the presentation as possible supporting libraries, but are not required by this baseline implementation.

## Data and privacy

Speaker profiles are saved locally in `data/profiles.json`. The file contains the speaker name and numerical feature vector, not the original recording. Do not commit real biometric profiles to a public repository. The included `.gitignore` excludes the generated data directory.

Obtain informed consent before recording or enrolling anyone. Provide a way to delete profiles and protect any biometric data you retain.

## Limitations

- MFCC summary statistics are a simple baseline and may not uniquely identify a person.
- Results can change with microphone quality, background noise, speaking style, language, and recording conditions.
- The `0.80` threshold is the project threshold from the presentation; it should be evaluated and tuned using representative validation recordings before any real use.
- A cosine similarity score is not a true identity probability.
- This project does not include anti-spoofing or liveness detection, so it should not be used as secure authentication.

## Troubleshooting

**No microphone is detected**
- Check operating-system microphone permissions.
- Confirm that the microphone works in another application.
- Check the devices available to `sounddevice`:

```bash
python -c "import sounddevice as sd; print(sd.query_devices())"
```

**Tkinter is missing on Linux**
- Install your distribution's Tkinter package (often named `python3-tk`), then run the application again.

**Installation errors**
- Use Python 3.10+ and install packages inside the activated virtual environment.
- Upgrade pip and retry `pip install -r requirements.txt`.

## License

MIT. See [LICENSE](LICENSE).
