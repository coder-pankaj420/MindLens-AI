from utils.emotion_detector import detect_emotion

text = "I am very confident and happy for yhe exam because of my preparation"

emotion = detect_emotion(text)

print(emotion)