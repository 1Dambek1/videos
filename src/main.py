import pathlib
import uuid
import aiofiles
import fastapi
from fastapi.responses import FileResponse


app = fastapi.FastAPI()
UPLOAD_DIR = pathlib.Path("videos")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.post("/upload")
async def upload_video(file:fastapi.UploadFile = fastapi.File(...)):
 ext = pathlib.Path(file.filename).suffix.lower()
 if ext not in [".mp4"]:
  raise fastapi.HTTPException(400)

 new_name = f"{uuid.uuid4()}{ext}"
 dist = UPLOAD_DIR / new_name


 async with aiofiles.open(dist,"wb") as f:
  while True:
   chunk = await file.read(1024*1034*1024) # 1 *1024 = 1кб *1024 = 1мб
   if not chunk:
    break
   await f.write(chunk)
 await file.close()
 return {"filename":new_name, "url": dist}


@app.get("/videos/{filename}")
async def get_video(filename:str):
 file = UPLOAD_DIR / filename
 return FileResponse(file, media_type="video/mp4")




@app.delete("/videos/{filename}")
async def get_video(filename:str):
 file = UPLOAD_DIR / filename
 file.unlink()
 return True
