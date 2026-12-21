# SMS phishing detection with BERT and Flask

**Completed in May 2025** · Cybersecurity · Python · PyTorch · Hugging Face Transformers

I built a local web app to check an SMS message for signs of phishing. My first version flagged routine messages, including a traffic update. That made me look more closely at how many examples of each class I was feeding the model.

![May 2025 prototype displaying a phishing prediction](demo.webp)

## What I built in May 2025

I fine-tuned bert-base-uncased for two labels, legitimate (0) and phishing (1). I converted each message into tokens and an attention mask, then used the Hugging Face Trainer to update BERT and its classification layer. I saved the tokenizer alongside the model so the Flask app could process new messages the same way.

When a user submits text, Flask runs the model locally and displays the class with the higher score. The app does not visit any links. Its prediction concerns the message's content and cannot establish who wrote it or whether a link is safe.

## What the saved files show

| Training detail | Value |
|---|---:|
| Rows labeled phishing | 170 |
| Rows labeled legitimate | 170 |
| Distinct message texts | 307 |
| Batch size | 8 |
| Epochs | 2 |
| Completed training steps | 86 |

There were 42 full batches and one smaller batch per epoch. That gives 43 × 2 = 86 steps, matching the [saved training state](records/trainer_state.json). The [training script](records/part4_train.py) used every row for training and did not measure validation accuracy. Its fallback treats invalid labels as legitimate. The recovered file contains only valid binary labels.

## Later portfolio review

I checked the archived CSVs for duplicates. The training file had 33 extra rows beyond the first occurrence of each text. None of the 50 comparison messages exactly matched a training text under the same Latin-1 decoding. Similar wording may still overlap. [Audit output](records/audit.txt) records these checks. The archive lacks per-message results needed to verify previous detection rates or user-study statistics.

The files in records preserve the original Python scripts and trainer state. The root web.py is a later revision that disables debug mode, loads files locally and replaces “Safe” with “No warning — safety unverified.” The screenshot shows the original interface. This is a classroom prototype.

## Run locally with the archived files

The public source package excludes the large checkpoint and raw SMS files. It includes the matching tokenizer and configuration. To run the app, copy the original model.safetensors into smishing-bert-model. For the optional audit, place smishing_data.csv and AI_Smishing_Examples.csv beside audit.py.

From the project root in Windows Command Prompt with Python 3.11 or later, run

```bat
python audit.py
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python web.py
```

Skip the audit command if you only have the model. Open http://127.0.0.1:5000 and enter fictional text. Stop with Ctrl+C. The archived training script requires pandas, datasets and accelerate in addition to the demo dependencies. Run it only in a separate directory with a copy of the training CSV to preserve the saved checkpoint.
