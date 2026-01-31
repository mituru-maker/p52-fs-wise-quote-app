from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

# CORS middleware for Render deployment
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Sample quotes data
quotes = [
    {"text": "人生で最も大切なことは、自分自身を信じることだ。", "author": "本田圭佑"},
    {"text": "成功は才能ではなく、結果だ。", "author": "本田圭佑"},
    {"text": "夢を持つことが、人生のスタート地点だ。", "author": "本田圭佑"},
    {"text": "諦めなければ、道は開ける。", "author": "本田圭佑"},
    {"text": "努力は裏切らない。", "author": "本田圭佑"},
    {"text": "今日できることを明日に延ばすな。", "author": "ベンジャミン・フランクリン"},
    {"text": "人生は一度きりだ。", "author": "スティーブ・ジョブズ"},
    {"text": "思考が現実を作る。", "author": "ブッダ"},
    {"text": "行動が成功の鍵だ。", "author": "ピーター・ドラッカー"},
    {"text": "失敗は成功のもと。", "author": "トーマス・エジソン"},
    {"text": "継続は力なり。", "author": "ことわざ"},
    {"text": "時間は最も貴重な資源だ。", "author": "ピーター・ドラッカー"},
    {"text": "学ぶことは生きることだ。", "author": "レオナルド・ダ・ヴィンチ"},
    {"text": "変化は唯一の不変だ。", "author": "ヘラクレイトス"},
    {"text": "知識は力だ。", "author": "フランシス・ベーコン"}
]

@app.get("/quote")
async def get_quote():
    quote = random.choice(quotes)
    return quote

@app.get("/")
async def root():
    return {"message": "Quote Generator API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
