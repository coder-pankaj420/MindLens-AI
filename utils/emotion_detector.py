from transformers import pipeline

emotion_pipeline = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=1
)

def detect_emotion(text):

    result = emotion_pipeline(text)

    emotion = result[0][0]["label"]
    confidence = result[0][0]["score"]

    return emotion, confidence