import speech_recognition as sr
import librosa
import soundfile as sf
import tempfile

def transcrever_opus(caminho_audio):
    try:
        # Carregar áudio opus com librosa
        audio_data, sample_rate = librosa.load(caminho_audio, sr=16000)
        
        # Salvar como arquivo temporário WAV
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_file:
            sf.write(temp_file.name, audio_data, sample_rate)
            
            # Transcrever
            r = sr.Recognizer()
            with sr.AudioFile(temp_file.name) as source:
                audio = r.record(source)
                texto = r.recognize_google(audio, language="en-US")
            
            return texto
    
    except Exception as e:
        return f"Erro: {e}"

# Usar
resultado = transcrever_opus("audio.opus")
print(resultado)