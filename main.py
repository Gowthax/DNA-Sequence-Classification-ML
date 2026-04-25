import joblib
import pandas as pd

# Load trained model and vectorizer
model = joblib.load("best_dna_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")


# Function to clean DNA sequence
def clean_sequence(sequence):
    sequence = sequence.upper()
    sequence = sequence.replace(" ", "").replace("\n", "")
    return sequence


# Function to predict class
def predict_dna(sequence):
    cleaned_seq = clean_sequence(sequence)
    
    # Convert to vector
    seq_vector = vectorizer.transform([cleaned_seq])
    
    # Predict
    prediction = model.predict(seq_vector)[0]
    
    return prediction


# Main execution
if __name__ == "__main__":
    print("🧬 DNA Sequence Classification System")
    print("-----------------------------------")
    
    user_input = input("Enter DNA Sequence (A/T/G/C): ")
    
    result = predict_dna(user_input)
    
    print(f"\nPredicted Class: {result}")