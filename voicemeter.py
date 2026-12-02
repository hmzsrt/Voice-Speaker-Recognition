


import os
import threading
import numpy as np
import sounddevice as sd
import librosa
import tkinter as tk
from tkinter import ttk, messagebox
from sklearn.metrics.pairwise import cosine_similarity


SAMPLE_RATE = 22050  #  Hz
RECORD_SECONDS = 4   #  recording in seconds

class VoiceBiometricApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice Biometric Identification System")
        self.root.geometry("460x420")
        self.root.resizable(False, False)

        # {name: feature_vector}
        self.enrolled_speakers = {}

        # Set up modern UI styling
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        self.build_gui()

    def build_gui(self):
        # Title Header
        title_label = ttk.Label(
            self.root, 
            text="🎙️ Voice Biometric System", 
            font=("Helvetica", 16, "bold")
        )
        title_label.pack(pady=15)

        #  Speaker Enrollment
        enroll_frame = ttk.LabelFrame(self.root, text=" 1. Enroll New Speaker ")
        enroll_frame.pack(fill="x", padx=20, pady=10)

        name_label = ttk.Label(enroll_frame, text="Speaker Name:")
        name_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.name_entry = ttk.Entry(enroll_frame, width=22)
        self.name_entry.grid(row=0, column=1, padx=10, pady=10)

        self.enroll_btn = ttk.Button(
            enroll_frame, 
            text="Record & Enroll", 
            command=self.start_enroll_thread
        )
        self.enroll_btn.grid(row=0, column=2, padx=10, pady=10)

        #  Speaker Identification
        identify_frame = ttk.LabelFrame(self.root, text=" 2. Identify Speaker ")
        identify_frame.pack(fill="x", padx=20, pady=10)

        self.identify_btn = ttk.Button(
            identify_frame, 
            text="🔍 Record & Identify Me", 
            command=self.start_identify_thread
        )
        self.identify_btn.pack(pady=15, fill="x", padx=20)

        # Status & Result Box
        self.status_label = ttk.Label(
            self.root, 
            text="Status: Ready", 
            font=("Helvetica", 10, "italic"),
            foreground="#555555"
        )
        self.status_label.pack(pady=5)

        self.result_box = tk.Label(
            self.root, 
            text="Waiting for voice input...", 
            font=("Helvetica", 12, "bold"), 
            bg="#2c3e50", 
            fg="#ecf0f1", 
            height=3, 
            relief="sunken"
        )
        self.result_box.pack(fill="x", padx=20, pady=10)


    def extract_voiceprint(self, audio_data: np.ndarray) -> np.ndarray:
        """
        Extracts Mel-Frequency Cepstral Coefficients (MFCCs) and spectral features 
        from raw audio signal to generate a unique 1D voice fingerprint vector.
        """

        signal = audio_data.flatten()
        
        # 1.  MFCC coefficients
        mfcc = librosa.feature.mfcc(y=signal, sr=SAMPLE_RATE, n_mfcc=20)
        
        # 2. extract spectral centroid (brightness/timbre of voice)
        centroid = librosa.feature.spectral_centroid(y=signal, sr=SAMPLE_RATE)
        
        # 3. extract Spectral rolloff
        rolloff = librosa.feature.spectral_rolloff(y=signal, sr=SAMPLE_RATE)
        
        # compute mean and standard deviation across time frames for each feature
        mfcc_mean = np.mean(mfcc, axis=1)
        mfcc_std = np.std(mfcc, axis=1)
        centroid_mean = np.mean(centroid, axis=1)
        rolloff_mean = np.mean(rolloff, axis=1)

        # concatenate into single fixed-size feature vector
        voiceprint = np.hstack([mfcc_mean, mfcc_std, centroid_mean, rolloff_mean])
        
        # normalize vector to unit length for cosine similarity evaluation
        norm = np.linalg.norm(voiceprint)
        if norm > 0:
            voiceprint = voiceprint / norm

        return voiceprint


    def record_audio(self) -> np.ndarray:
        """Records microphone input for the specified duration."""
        self.update_status(f"🔴 Recording for {RECORD_SECONDS} seconds... Speak now!")
        audio = sd.rec(
            int(RECORD_SECONDS * SAMPLE_RATE), 
            samplerate=SAMPLE_RATE, 
            channels=1, 
            dtype='float32'
        )
        sd.wait()  #  recording finishes
        return audio

    def update_status(self, text: str):
        self.status_label.config(text=f"Status: {text}")
        self.root.update_idletasks()

    def set_buttons_state(self, state: str):
        self.enroll_btn.config(state=state)
        self.identify_btn.config(state=state)

    #  thread handling
    def start_enroll_thread(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("Missing Name", "Please enter a speaker name first!")
            return
        
        self.set_buttons_state("disabled")
        threading.Thread(target=self.enroll_speaker, args=(name,), daemon=True).start()

    def start_identify_thread(self):
        if not self.enrolled_speakers:
            messagebox.showwarning("No Speakers", "Please enroll at least one speaker first!")
            return
        
        self.set_buttons_state("disabled")
        threading.Thread(target=self.identify_speaker, daemon=True).start()

    # core logic 
    def enroll_speaker(self, name: str):
        try:
            audio = self.record_audio()
            self.update_status("Processing audio vector...")
            voiceprint = self.extract_voiceprint(audio)
            
            # store in speaker database
            self.enrolled_speakers[name] = voiceprint
            
            self.result_box.config(
                text=f"✅ Enrolled: {name}", 
                bg="#27ae60", 
                fg="#ffffff"
            )
            self.update_status(f"Enrolled profile for '{name}' successfully.")
            self.name_entry.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to record audio: {str(e)}")
            self.update_status("Error occurred.")
        finally:
            self.set_buttons_state("normal")

    def identify_speaker(self):
        try:
            audio = self.record_audio()
            self.update_status("Comparing voice against database...")
            test_voiceprint = self.extract_voiceprint(audio)

            best_match = None
            highest_score = -1.0

            # compare test voice vector against all enrolled profiles using cosine similarity
            for speaker_name, stored_voiceprint in self.enrolled_speakers.items():
                similarity = cosine_similarity(
                    test_voiceprint.reshape(1, -1), 
                    stored_voiceprint.reshape(1, -1)
                )[0][0]

                if similarity > highest_score:
                    highest_score = similarity
                    best_match = speaker_name

            # threshold for verification 
            SIMILARITY_THRESHOLD = 0.80

            if highest_score >= SIMILARITY_THRESHOLD:
                confidence_pct = round(float(highest_score) * 100, 1)
                self.result_box.config(
                    text=f"Hello {best_match}!\n(Confidence: {confidence_pct}%)", 
                    bg="#2980b9", 
                    fg="#ffffff"
                )
                self.update_status(f"Identified as {best_match}.")
            else:
                self.result_box.config(
                    text="❌ Unknown Speaker\n(Voice match below threshold)", 
                    bg="#c0392b", 
                    fg="#ffffff"
                )
                self.update_status("No matching enrolled voice found.")

        except Exception as e:
            messagebox.showerror("Error", f"Failed during identification: {str(e)}")
            self.update_status("Error occurred.")
        finally:
            self.set_buttons_state("normal")


if __name__ == "__main__":
    root = tk.Tk()
    app = VoiceBiometricApp(root)
    root.mainloop()
