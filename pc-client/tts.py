def speak(text: str, enabled: bool = True) -> None:
    if not enabled:
        return
    try:
        import pyttsx3

        engine = pyttsx3.init()
        engine.setProperty("rate", 165)
        engine.say(str(text))
        engine.runAndWait()
    except Exception:
        pass
