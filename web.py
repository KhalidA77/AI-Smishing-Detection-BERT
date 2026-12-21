from transformers import BertTokenizer, BertForSequenceClassification
import torch
from flask import Flask, request, render_template_string

# Load the trained model and tokenizer
tokenizer = BertTokenizer.from_pretrained("./smishing-bert-model", local_files_only=True)
model = BertForSequenceClassification.from_pretrained("./smishing-bert-model", local_files_only=True)

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Smishing Detection Web App</title>
</head>
<body>
    <h1>📱 Smishing Detection (BERT Trained Model)</h1>
    <form method="post">
        <label>Enter Message:</label><br>
        <textarea name="message" rows="4" cols="50"></textarea><br><br>
        <input type="submit" value="Check">
    </form>
    {% if result %}
    <h2>Result: {{ result }}</h2>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        message = request.form["message"]

        # Tokenize the input
        inputs = tokenizer(message, return_tensors="pt", padding=True, truncation=True)

        # Predict
        with torch.no_grad():
            outputs = model(**inputs)
            logits = outputs.logits
            prediction = torch.argmax(logits, dim=1).item()

        # Show result
        result = "⚠️ Phishing!" if prediction == 1 else "No warning — safety unverified"

    return render_template_string(html, result=result)

if __name__ == "__main__":
    app.run(debug=False)
