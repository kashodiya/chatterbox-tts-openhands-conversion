
import speech_recognition as sr

def audio_to_text(audio_file):
    recognizer = sr.Recognizer()
    
    with sr.AudioFile(audio_file) as source:
        audio_data = recognizer.record(source)
        
        try:
            text = recognizer.recognize_google(audio_data)
            return text
        except sr.UnknownValueError:
            return "Speech Recognition could not understand audio"
        except sr.RequestError as e:
            return f"Could not request results from Speech Recognition service; {e}"

if __name__ == "__main__":
    audio_file = "/workspace/reference_audio.wav"
    text = audio_to_text(audio_file)
    
    print("Transcribed Text:")
    print(text)
    
    # Save the transcribed text to a file
    with open("/workspace/transcribed_text.txt", "w") as f:
        f.write(text)
    
    print("Text saved to transcribed_text.txt")
