
import joblib

# Load trained model
model = joblib.load("model/spam_classifier.pkl")

print("\n===== FAKE MAIL DETECTION SYSTEM =====")

while True:
    message = input("\nEnter your email/message (or type exit): ")

    if message.lower() == "exit":
        print("Thank you for using Fake Mail Detection!")
        break

    prediction = model.predict([message])

    if prediction[0] == 1:
        print("Result: SPAM EMAIL")
    else:
        print("Result: HAM EMAIL")
        

