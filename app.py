from fastapi import FastAPI, UploadFile, File, Query
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
import uvicorn
from config import FS, HIGH, MAX_BYTES
from signal_processor import process_biosignal

app = FastAPI(title="ECG Analysis — Variant 22")

@app.exception_handler(RequestValidationError)
async def validation_error(request, exc):
    return JSONResponse(status_code=422, content={"status":"error","detail":"Некорректные параметры запроса"})

@app.post("/analyze")
async def analyze_signal(file: UploadFile = File(...), fs: float = Query(FS, gt=2*HIGH, allow_inf_nan=False)):
    try:
        if not (file.filename or "").lower().endswith((".txt",".csv")):
            raise ValueError("Допустимы TXT и CSV")
        data = await file.read(MAX_BYTES+1)
        if len(data)>MAX_BYTES:
            raise ValueError("Файл слишком велик")
        raw_signal = [float(line.strip()) for line in data.decode("utf-8-sig").splitlines() if line.strip()]
        return {"status":"success","fs":fs,**process_biosignal(raw_signal,fs)}
    except (ValueError, UnicodeError) as exc:
        return JSONResponse(status_code=400,content={"status":"error","detail":str(exc)})

if __name__ == "__main__":
    uvicorn.run("app:app",host="127.0.0.1",port=8000)
