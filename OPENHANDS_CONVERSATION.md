
# Audio Processing and Voice Cloning with Chatterbox


## My prompt
I have uploaded a screen recording with audio file sample-screen-rec-1.mov. Extract audio from my video. Use that audio as a reference audio file. Convert audio to text. Using https://github.com/resemble-ai/chatterbox github project generate new audio file using my text and original audio as a refrerence audio file.

## Task Overview
Extract audio from a video file, transcribe it to text, and generate a new audio file using the original voice as a reference with the Chatterbox TTS system.

## Steps Completed

### 1. Extracted Audio from Video
Used ffmpeg to extract the audio track from the video file:
```bash
ffmpeg -i /workspace/sample-screen-rec-1.mov -q:a 0 -map a /workspace/reference_audio.wav
```

### 2. Transcribed Audio to Text
- Installed necessary dependencies (SpeechRecognition and FLAC)
- Created a Python script to convert audio to text using Google's Speech Recognition API
- Successfully transcribed the audio to: 
  > "hi this is my video recording and I'm going to convert this into my own voice using TTS so I'll be recording it and converting it so thank you very much"

### 3. Set Up Chatterbox TTS
- Cloned the Chatterbox repository from GitHub: https://github.com/resemble-ai/chatterbox
- Installed the package and its dependencies

### 4. Generated New Audio
- Created a Python script to generate a new audio file using the transcribed text and the reference audio
- Successfully generated a new audio file that mimics the voice characteristics of the original speaker

### 5. Created a Web Interface for Comparison
- Developed a simple HTML page to compare the original and generated audio files
- Started a web server to host the comparison page
- Verified that both audio files play correctly

## Files Created
- `/workspace/reference_audio.wav` - Extracted audio from the video
- `/workspace/transcribed_text.txt` - Text transcription of the audio
- `/workspace/generate_audio.py` - Script to generate new audio using Chatterbox
- `/workspace/generated_audio.wav` - The final generated audio file
- `/workspace/audio_comparison.html` - Web interface to compare audio files

## Technical Details
- Used ffmpeg for audio extraction
- Used SpeechRecognition library with Google's API for transcription
- Used Chatterbox TTS for voice cloning and audio generation
- The Chatterbox model uses a 0.5B Llama backbone and supports voice cloning through audio prompting
- The generated audio includes a watermark as part of Chatterbox's responsible AI practices

## Results
The system successfully extracted audio from the video, transcribed it to text, and generated a new audio file that mimics the voice characteristics of the original speaker. The web interface allows for easy comparison between the original and generated audio.
