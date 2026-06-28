from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from solver import solve_sudoku
from generator import create_puzzle
import pathlib

app = FastAPI(title="Sudoku Çözücü")

class SudokuRequest(BaseModel):
    board: str

class GenerateRequest(BaseModel):
    difficulty: str = 'easy'

@app.post("/api/solve")
async def solve(req: SudokuRequest):
    if len(req.board) != 81 or not req.board.isdigit():
        return JSONResponse({"error": "Geçersiz sudoku formatı."}, status_code=400)
    result = solve_sudoku(req.board)
    if result is None:
        return JSONResponse({"error": "Bu sudoku çözülemez."}, status_code=422)
    return {"solved": result}

@app.post("/api/generate")
async def generate(req: GenerateRequest):
    if req.difficulty not in ('easy', 'medium', 'hard', 'expert'):
        return JSONResponse({"error": "Geçersiz zorluk seviyesi."}, status_code=400)
    puzzle = create_puzzle(req.difficulty)
    return {"puzzle": puzzle}

@app.get("/", response_class=HTMLResponse)
async def index():
    html = pathlib.Path("templates/index.html").read_text(encoding="utf-8")
    return HTMLResponse(content=html)
