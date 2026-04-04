# In questo file creiamo lo script che permettera' di ascoltare dal nostro microfono quello che diciamo (decidiamo noi per quanti secondi)
# L'audio viene salvato in un file e poi viene convertito in testo
import sounddevice as sd  # serve per far partire la registrazione
import scipy.io.wavfile as wav  # serve per salvare l'audio
import speech_recognition as sr  # serve per riconoscimento del parlato e conversione in testo

durata_registrazione = 5
segmenti_al_sec = 44000  # samplerate

def trascrizione_audio():
    global durata_registrazione, segmenti_al_sec

# ora avviamo la registrazione
print("Sta per partire la registrazione, quindi di qualcosa per i prossimi 5 secondi!")
# creiamo la registrazione
registrazione = sd.rec(int(durata_registrazione * segmenti_al_sec), samplerate=segmenti_al_sec, channels=1,dtype='int16')
# sounddevice aspetta che l'utente finisca di registrare
sd.wait()
wav.write('audio.wav', segmenti_al_sec, registrazione)
print("Registrazione terminata con successo, a breve avrai la tua trascrizione....")
# siamo arrivati ad avere il file salvato, ora dobbiamo andare a creare la trascrizione
trascrittore = sr.Recognizer()
with sr.AudioFile("audio.wav") as source:
    audio = trascrittore.record(source)  # il trascrittore apre il file audio salvato prima e lo va ad ascoltare 
try:
    # ora il nostro trascrittore deve trasformare l'audio in testo
    testo_trascritto = trascrittore.recognize_google(audio, language="it-IT")
    print(testo_trascritto)
except sr.UnknownValueError:             # - se Google non è riuscito a comprendere il discorso a causa di rumori o silenzi
    print("Il parlato non è stato riconosciuto.")
except sr.RequestError as e:             # - se non c'è connessione Internet o l'API non è disponibile
    print(f"Errore di servizio: {e}")