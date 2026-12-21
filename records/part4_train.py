from transformers import BertTokenizer, BertForSequenceClassification, Trainer, TrainingArguments
from datasets import Dataset
import pandas as pd
import torch

# Load CSV dataset
df = pd.read_csv("smishing_data.csv", names=["Label", "Message"], encoding="latin1", skiprows=1)

# Load tokenizer and model
tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
model = BertForSequenceClassification.from_pretrained("bert-base-uncased", num_labels=2)

# Tokenize function
def tokenize_function(examples):
    return tokenizer(examples["Message"], padding="max_length", truncation=True)

# Convert DataFrame to Dataset
dataset = Dataset.from_pandas(df)

# Tokenize dataset
tokenized_datasets = dataset.map(tokenize_function, batched=True)

# Remove unneeded columns
tokenized_datasets = tokenized_datasets.remove_columns(["Message"])

# Rename Label to labels
tokenized_datasets = tokenized_datasets.rename_column("Label", "labels")

# Safe cast labels (IMPORTANT FIX TO AVOID "Label" HEADER STRING ERROR)
def safe_cast_label(example):
    try:
        example["labels"] = int(example["labels"])
    except:
        example["labels"] = 0  # Default to safe
    return example

tokenized_datasets = tokenized_datasets.map(safe_cast_label)

# Set format for PyTorch
tokenized_datasets.set_format("torch")

# Define training arguments
training_args = TrainingArguments(
    output_dir="./smishing-bert-model",
    num_train_epochs=2,
    per_device_train_batch_size=8,
    save_total_limit=1,
)

# Initialize Trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_datasets,
)

# Train the model
trainer.train()

# Save the model and tokenizer
model.save_pretrained("./smishing-bert-model")
tokenizer.save_pretrained("./smishing-bert-model")

print("✅ Training complete and model saved!")
