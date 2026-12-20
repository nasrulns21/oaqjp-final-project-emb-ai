# Final project: Emotion Detector

Flask application using the IBM Skills Network Watson NLP emotion service.
Based on the IBM Skills Network final project template.

## Run

Install dependencies with `python -m pip install -r requirements.txt`.
Run `python server.py` and open http://localhost:5000.
The Watson endpoint may require the Skills Network environment.

## Verify

Run `python -m unittest -v test_emotion_detection` for mocked unit tests.
Run `python -m pylint server.py` to inspect the Flask module.
Live service results depend on availability of the Watson endpoint.
