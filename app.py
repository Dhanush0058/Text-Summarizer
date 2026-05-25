from fastapi import FastAPI, Request
from pydantic import BaseModel
from transformers import T5ForConditionalGeneration, AutoTokenizer
from starlette.responses import FileResponse
import torch
import re


app = FastAPI(title="Text Summarizer App", description="Text Summarizer Using T5", version="1.0")

# model and tokenizer
model = T5ForConditionalGeneration.from_pretrained("./saved_model")
tokenizer = AutoTokenizer.from_pretrained("./saved_model")

# Device
if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
    device = torch.device("mps")
elif torch.cuda.is_available():
    device = torch.device("cuda")
else:
    device = torch.device("cpu")
model.to(device)

# input schema
class DialogueInput(BaseModel):
    dialogue: str


# cleaning data
def cleaning_data(text: str) -> str:
    text = re.sub(r"\r\n", " ", text)
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"<.*?>", "", text)
    return text.strip()


# summarizing data
def summarizing(dialogue: str) -> str:
    dialogue = cleaning_data(dialogue)

    # tokenize the data
    inputs = tokenizer(
        dialogue,
        padding="max_length",
        max_length=512,
        truncation=True,
        return_tensors="pt",
    )

    # move tensors to device
    inputs = {k: v.to(device) for k, v in inputs.items()}

    # generate summary  ==> token_ids
    targets = model.generate(
        input_ids=inputs["input_ids"],
        attention_mask=inputs.get("attention_mask"),
        max_length=150,
        num_beams=4,
        early_stopping=True,
    )

    # token id convert into summary ==> decoding
    summary = tokenizer.decode(targets[0], skip_special_tokens=True)

    return summary


# API endpoints
@app.post("/summarize/")
async def summarize(dialogue_input: DialogueInput):
    summary = summarizing(dialogue_input.dialogue)
    return {"summary": summary}


@app.get("/")
async def home(request: Request):
    return FileResponse("index.html")

