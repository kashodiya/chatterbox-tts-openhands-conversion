
import torchaudio as ta
import torch
from chatterbox.tts import ChatterboxTTS

# Automatically detect the best available device
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    device = "cpu"

print(f"Using device: {device}")

# Load the transcribed text
with open("/workspace/transcribed_text.txt", "r") as f:
    text = f.read().strip()

print(f"Transcribed text: {text}")

# Path to the reference audio
AUDIO_PROMPT_PATH = "/workspace/reference_audio.wav"

# Initialize the model
model = ChatterboxTTS.from_pretrained(device=device)

# Generate audio using the reference voice
print("Generating audio with the reference voice...")
wav = model.generate(text, audio_prompt_path=AUDIO_PROMPT_PATH)

# Save the generated audio
output_path = "/workspace/generated_audio.wav"
ta.save(output_path, wav, model.sr)
print(f"Generated audio saved to: {output_path}")
