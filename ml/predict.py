import joblib

model = joblib.load("ml/saved_model/model.joblib")

print("Model loaded successfully!")
flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(flower)

print("Prediction:", prediction)