"""Flask interface for the emotion detection application."""
from flask import Flask, render_template_string, request
from EmotionDetection import emotion_detector

app = Flask(__name__)
PAGE = """
<!doctype html>
<html lang="en"><head><title>Emotion Detector</title>
<style>
body {font-family: Arial, sans-serif; background: #f1f5f9; color: #142b40;}
main {max-width: 700px; margin: 70px auto; padding: 32px; background: white;
border-radius: 12px;} textarea {width: 95%; padding: 12px; font: inherit;}
button {margin-top: 14px; padding: 10px 20px; background: #006b75;
color: white; border: 0; border-radius: 5px;} .result {padding: 16px;
background: #e8f3f3; margin-top: 20px;}
</style></head><body><main><h1>Emotion Detector</h1>
<form method="post"><label for="statement">Enter a statement</label><br>
<textarea id="statement" name="statement" rows="5">{{ statement }}</textarea><br>
<button type="submit">Analyze emotion</button></form>
{% if result %}<div class="result" role="status">{{ result }}</div>{% endif %}
</main></body></html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    """Render the form and validate user input."""
    statement = request.form.get("statement", "")
    result = None
    if request.method == "POST":
        result = (emotion_detector(statement) if statement.strip()
                  else "Invalid text! Please try again!")
    return render_template_string(PAGE, statement=statement, result=result)


@app.route("/emotionDetector", methods=["GET"])
def detect():
    """Provide a text-based endpoint for testing."""
    statement = request.args.get("textToAnalyze", "")
    if not statement.strip():
        return "Invalid text! Please try again!", 400
    return emotion_detector(statement), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
