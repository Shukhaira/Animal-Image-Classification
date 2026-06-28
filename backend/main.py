# # from fastapi import FastAPI, File, UploadFile, HTTPException
# # from fastapi.middleware.cors import CORSMiddleware
# # from fastapi.responses import JSONResponse
# # import torch
# # import torch.nn as nn
# # import torchvision.transforms as transforms
# # import torchvision.models as models
# # from PIL import Image
# # import numpy as np
# # import io

# # # ── Rebuild the exact same architecture from your Colab notebook ──
# # def build_model():
# #     model = models.resnet50(weights=None)  # ResNet50 skeleton
# #     # Replace the final fc layer to match your custom head
# #     model.fc = nn.Sequential(
# #         nn.Linear(2048, 256),
# #         nn.ReLU(inplace=True),
# #         nn.Dropout(p=0.4),
# #         nn.Linear(256, 10),
# #     )
# #     return model

# # # Load model and weights
# # MODEL_PATH = "model_weights.pt"
# # model = build_model()
# # model.load_state_dict(torch.load(MODEL_PATH, map_location="cpu"))
# # model.eval()

# # # Animals10 Kaggle dataset — Italian folder names (sorted alphabetically)
# # CLASS_LABELS = [
# #     "cane",       # dog
# #     "cavallo",    # horse
# #     "elefante",   # elephant
# #     "farfalla",   # butterfly
# #     "gallina",    # chicken
# #     "gatto",      # cat
# #     "mucca",      # cow
# #     "pecora",     # sheep
# #     "ragno",      # spider
# #     "scoiattolo", # squirrel
# # ]

# # ENGLISH = {
# #     "cane": "Dog", "cavallo": "Horse", "elefante": "Elephant",
# #     "farfalla": "Butterfly", "gallina": "Chicken", "gatto": "Cat",
# #     "mucca": "Cow", "pecora": "Sheep", "ragno": "Spider", "scoiattolo": "Squirrel"
# # }

# # transform = transforms.Compose([
# #     transforms.Resize((224, 224)),
# #     transforms.ToTensor(),
# #     transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
# # ])

# # app = FastAPI(title="Animal Classifier API")

# # app.add_middleware(
# #     CORSMiddleware,
# #     allow_origins=["*"],
# #     allow_methods=["*"],
# #     allow_headers=["*"],
# # )

# # @app.get("/")
# # def root():
# #     return {"status": "ok", "message": "Animal Classifier API is running 🐾"}

# # @app.post("/predict")
# # async def predict(file: UploadFile = File(...)):
# #     if not file.content_type.startswith("image/"):
# #         raise HTTPException(status_code=400, detail="File must be an image")

# #     image_bytes = await file.read()

# #     try:
# #         img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
# #         tensor = transform(img).unsqueeze(0)

# #         with torch.no_grad():
# #             output = model(tensor)
# #             probs = torch.softmax(output, dim=1).numpy()[0]

# #         top_idx = int(np.argmax(probs))
# #         italian_label = CLASS_LABELS[top_idx]
# #         english_label = ENGLISH[italian_label]

# #         predictions = sorted([
# #             {"label": ENGLISH[CLASS_LABELS[i]], "confidence": float(probs[i])}
# #             for i in range(len(CLASS_LABELS))
# #         ], key=lambda x: x["confidence"], reverse=True)

# #         return JSONResponse({
# #             "label":       english_label,
# #             "confidence":  float(probs[top_idx]),
# #             "predictions": predictions,
# #         })

# #     except Exception as e:
# #         raise HTTPException(status_code=500, detail=str(e))
# from fastapi import FastAPI, File, UploadFile, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.responses import JSONResponse
# import torch
# import torch.nn as nn
# import torchvision.transforms as transforms
# import torchvision.models as models
# from PIL import Image
# import numpy as np
# import io

# # ── Rebuild the exact same architecture from your Colab notebook ──
# def build_model():
#     model = models.resnet50(weights=None)  # ResNet50 skeleton
#     # Replace the final fc layer to match your custom head
#     model.fc = nn.Sequential(
#         nn.Flatten(),          # index 0  (unused for resnet but shifts numbering)
#         nn.Linear(2048, 512),  # index 1  → matches fc.1.weight / fc.1.bias
#         nn.ReLU(inplace=True), # index 2
#         nn.Dropout(p=0.4),     # index 3
#         nn.Linear(512, 10),    # index 4  → matches fc.4.weight / fc.4.bias
#     )
#     return model

# # Load model and weights
# MODEL_PATH = "resnet50_weights.pt"  # updated from model_weights.pt
# model = build_model()
# model.load_state_dict(torch.load(MODEL_PATH, map_location="cpu"))
# model.eval()

# # Animals10 Kaggle dataset — Italian folder names (sorted alphabetically)
# CLASS_LABELS = [
#     "cane",       # dog
#     "cavallo",    # horse
#     "elefante",   # elephant
#     "farfalla",   # butterfly
#     "gallina",    # chicken
#     "gatto",      # cat
#     "mucca",      # cow
#     "pecora",     # sheep
#     "ragno",      # spider
#     "scoiattolo", # squirrel
# ]

# ENGLISH = {
#     "cane": "Dog", "cavallo": "Horse", "elefante": "Elephant",
#     "farfalla": "Butterfly", "gallina": "Chicken", "gatto": "Cat",
#     "mucca": "Cow", "pecora": "Sheep", "ragno": "Spider", "scoiattolo": "Squirrel"
# }

# transform = transforms.Compose([
#     transforms.Resize((224, 224)),
#     transforms.ToTensor(),
#     transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
# ])

# app = FastAPI(title="Animal Classifier API")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# @app.get("/")
# def root():
#     return {"status": "ok", "message": "Animal Classifier API is running 🐾"}

# @app.post("/predict")
# async def predict(file: UploadFile = File(...)):
#     if not file.content_type.startswith("image/"):
#         raise HTTPException(status_code=400, detail="File must be an image")

#     image_bytes = await file.read()

#     try:
#         img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
#         tensor = transform(img).unsqueeze(0)

#         with torch.no_grad():
#             output = model(tensor)
#             probs = torch.softmax(output, dim=1).numpy()[0]

#         top_idx = int(np.argmax(probs))
#         italian_label = CLASS_LABELS[top_idx]
#         english_label = ENGLISH[italian_label]

#         predictions = sorted([
#             {"label": ENGLISH[CLASS_LABELS[i]], "confidence": float(probs[i])}
#             for i in range(len(CLASS_LABELS))
#         ], key=lambda x: x["confidence"], reverse=True)

#         return JSONResponse({
#             "label":       english_label,
#             "confidence":  float(probs[top_idx]),
#             "predictions": predictions,
#         })

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import torch
import torch.nn as nn
import torchvision.transforms as transforms
import torchvision.models as models
from PIL import Image
import numpy as np
import io

def build_model():
    model = models.efficientnet_b2(weights=None)
    model.classifier = nn.Sequential(
        nn.Dropout(p=0.4, inplace=False),
        nn.Linear(1408, 512),
        nn.ReLU(inplace=True),
        nn.Dropout(p=0.3, inplace=False),
        nn.Linear(512, 10),
    )
    return model

MODEL_PATH = "efficientnet_b2_weights.pt"
model = build_model()
model.load_state_dict(torch.load(MODEL_PATH, map_location="cpu"))
model.eval()

# English alphabetical order — matches how the model was trained
CLASS_LABELS = [
    "butterfly",
    "cat",
    "chicken",
    "cow",
    "dog",
    "elephant",
    "horse",
    "sheep",
    "spider",
    "squirrel",
]

ENGLISH = {c: c.capitalize() for c in CLASS_LABELS}

transform = transforms.Compose([
    transforms.Resize((260, 260)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])

app = FastAPI(title="Animal Classifier API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok", "message": "Animal Classifier API is running 🐾"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")

    image_bytes = await file.read()

    try:
        img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        tensor = transform(img).unsqueeze(0)

        with torch.no_grad():
            output = model(tensor)
            probs = torch.softmax(output, dim=1).numpy()[0]

        top_idx = int(np.argmax(probs))
        label = CLASS_LABELS[top_idx]

        predictions = sorted([
            {"label": CLASS_LABELS[i].capitalize(), "confidence": float(probs[i])}
            for i in range(len(CLASS_LABELS))
        ], key=lambda x: x["confidence"], reverse=True)

        return JSONResponse({
            "label":       label.capitalize(),
            "confidence":  float(probs[top_idx]),
            "predictions": predictions,
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))