responses = {
    "hello": "Hey! How are you?",
    "hi": "Hello! What's up?",
    "سلام": "سلام! خوبی؟",
    "چطوری؟": "ممنون، خوبم!",
    "کجایی؟": "فعلاً مشغولم.",
}

while True:
    message = input("Message (q to quit): ").strip().casefold()
    if message == "q":
        break
    print("Jarvis:", responses.get(message, "(no reply)"))