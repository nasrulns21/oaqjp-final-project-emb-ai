"""Call the IBM Skills Network Watson NLP emotion endpoint."""
import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1."
    "NlpService/EmotionPredict"
)
EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return formatted emotion scores and the dominant emotion."""
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return "Invalid input. Please enter a non-empty statement."
    try:
        response = requests.post(
            URL, json={"rawDocument": {"text": text_to_analyze}},
            headers={"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"},
            timeout=30,
        )
        if response.status_code == 400:
            return "Invalid input. Please enter a valid statement."
        response.raise_for_status()
        values = response.json()["emotionPredictions"][0]["emotion"]
        scores = {emotion: float(values[emotion]) for emotion in EMOTIONS}
    except (requests.RequestException, ValueError, KeyError, IndexError, TypeError):
        return "Emotion service unavailable. Please try again later."
    dominant = max(scores, key=scores.get)
    formatted = ", ".join(f"'{key}': {value:.4f}" for key, value in scores.items())
    return (
        f"For the given statement, the system response is {formatted}. "
        f"The dominant emotion is {dominant}."
    )
