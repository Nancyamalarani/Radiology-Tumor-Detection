from preprocessing import load_data
from model import build_model
from sklearn.model_selection import train_test_split

print("Loading data...")
X, y = load_data("data")
print("Number of images loaded:", len(X))

X = X / 255.0
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Starting training...")
model = build_model()
model.fit(X_train, y_train, epochs=5, validation_data=(X_test, y_test))
print("Training completed.")
model.save("tumor_model.h5")
print("Model saved.")