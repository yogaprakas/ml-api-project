import joblib


# Load the saved model
model = joblib.load("ml/saved_model/model.joblib")

print("Model loaded successfully!")


# New flower data
flower = [[5.1, 3.5, 1.4, 0.2]]


# Make prediction
prediction = model.predict(flower)


# Convert prediction number to flower name
flower_names = ["setosa", "versicolor", "virginica"]

print("Prediction:", flower_names[prediction[0]])