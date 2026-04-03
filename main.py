from fastapi import FastAPI, UploadFile, File
import pandas as pd
from service.cleaning import clean_data
import io
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/clean")
async def clean_file(file: UploadFile = File(...)):
    
    content = await file.read()

    if file.filename.endswith(".csv"):
        df = pd.read_csv(io.BytesIO(content))
    elif file.filename.endswith(".xlsx"):
        df = pd.read_excel(io.BytesIO(content))
    else:
        return {"error": "Formato não suportado"}

    df_clean = clean_data(df)

    output = io.StringIO()
    df_clean.to_csv(output, index=False)
    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition": f"attachment; filename=cleaned_{file.filename}"
        }
    )