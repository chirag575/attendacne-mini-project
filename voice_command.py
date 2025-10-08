import threading
import speech_recognition as sr

class VoiceCommand:
    def __init__(self, commands=None, callback=None, trigger_phrase="take attendance"):
        # For backward compatibility, if callback and trigger_phrase provided
        if callback and trigger_phrase:
            self.commands = {trigger_phrase.lower(): callback}
        elif commands:
            self.commands = {phrase.lower(): cb for phrase, cb in commands.items()}
        else:
            self.commands = {}
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.listening = False
        self.thread = None

    def start_listening(self):
        if not self.listening:
            self.listening = True
            self.thread = threading.Thread(target=self._listen_in_background)
            self.thread.daemon = True
            self.thread.start()

    def stop_listening(self):
        self.listening = False
        if self.thread:
            self.thread.join(timeout=1)
            self.thread = None

    def _listen_in_background(self):
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)
        while self.listening:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, phrase_time_limit=5)
                command = self.recognizer.recognize_google(audio).lower()
                for phrase, callback in self.commands.items():
                    if phrase in command:
                        callback()
                        break  # Execute only the first matching command
            except sr.UnknownValueError:
                # Could not understand audio
                continue
            except sr.RequestError:
                # API was unreachable or unresponsive
                continue
            except Exception:
                continue
