from tensorflow.keras.models import load_model
from preprocessing import load_data
from sklearn.metrics import classification_report

model = load_model("tumor_model.h5")

X, y = load_data("data")
X = X / 255.0

predictions = model.predict(X)
predictions = (predictions > 0.5).astype(int)

print(classification_report(y, predictions))