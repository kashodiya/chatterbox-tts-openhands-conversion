
# Voice Cloning with Chatterbox TTS

This project demonstrates how to extract audio from a video file, transcribe it to text, and then generate a new audio file that mimics the original voice using the [Chatterbox TTS](https://github.com/resemble-ai/chatterbox) system.

## Overview

The project follows these main steps:
1. Extract audio from a video file
2. Transcribe the audio to text
3. Use the transcribed text and original audio to generate a new audio file with the same voice characteristics

## Components

### Audio Extraction
- Uses `ffmpeg` to extract audio from video files
- Saves the audio as a WAV file for further processing

### Speech-to-Text
- Uses the `SpeechRecognition` library with Google's Speech Recognition API
- Converts spoken words in the audio file to text

### Voice Cloning
- Uses Resemble AI's Chatterbox TTS system
- Takes the original audio as a reference for voice characteristics
- Generates new audio that sounds like the original speaker saying the transcribed text

### Web Interface
- Simple HTML page to compare original and generated audio
- Allows for easy A/B testing of the voice cloning results

## Files in this Repository

- `audio_to_text.py` - Python script to convert audio to text
- `generate_audio.py` - Python script to generate new audio using Chatterbox
- `audio_comparison.html` - Web interface to compare audio files
- `reference_audio.wav` - Extracted audio from the video
- `generated_audio.wav` - The final generated audio file
- `transcribed_text.txt` - Text transcription of the audio
- `OPENHANDS_CONVERSATION.md` - Documentation of the development process

## Requirements

- Python 3.11+
- ffmpeg
- SpeechRecognition library
- FLAC command-line tool
- Chatterbox TTS (and its dependencies)

## Installation

1. Clone this repository
2. Install ffmpeg and FLAC:
   ```bash
   apt-get update && apt-get install -y ffmpeg flac
   ```
3. Install Python dependencies:
   ```bash
   pip install SpeechRecognition
   ```
4. Install Chatterbox:
   ```bash
   pip install chatterbox-tts
   ```
   
   Or install from source:
   ```bash
   git clone https://github.com/resemble-ai/chatterbox.git
   cd chatterbox
   pip install -e .
   ```

## Usage

### Extract Audio from Video
```bash
ffmpeg -i your_video.mov -q:a 0 -map a reference_audio.wav
```

### Transcribe Audio to Text
```bash
python audio_to_text.py
```

### Generate New Audio
```bash
python generate_audio.py
```

### View Comparison
Start a web server and open the comparison page:
```bash
python -m http.server 8000
```
Then navigate to `http://localhost:8000/audio_comparison.html`

## Technical Details

- The Chatterbox model uses a 0.5B Llama backbone
- The generated audio includes a watermark as part of Chatterbox's responsible AI practices
- The model supports emotion exaggeration control for more expressive speech

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgements

- [Resemble AI](https://resemble.ai) for creating and open-sourcing the Chatterbox TTS system
- Google's Speech Recognition API for transcription services
