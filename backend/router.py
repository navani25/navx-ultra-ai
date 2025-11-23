from fastapi import APIRouter
from pydantic import BaseModel

from .model_interface import NavXModel
from .skills.general_core import GENERAL_SYSTEM_PROMPT
from .skills.dev_core import DEV_SYSTEM_PROMPT
from .skills.anime_game_core import ANIME_GAME_SYSTEM_PROMPT
from .skills.assistant_core import ASSISTANT_SYSTEM_PROMPT
from .skills.edu_core import EDU_SYSTEM_PROMPT

router = APIRouter()
model = None

class ChatRequest(BaseModel):
    mode: str  # "general", "dev", "anime_game", "assistant", "edu"
    message: str

def get_model() -> NavXModel:
    global model
    if model is None:
        # Lazy initialisation, so the app starts quickly.
        model = NavXModel()
    return model

@router.post("/chat")
async def chat(req: ChatRequest):
    navx = get_model()
    mode = req.mode.lower().strip()
    user_message = req.message

    if mode == "general":
        system_prompt = GENERAL_SYSTEM_PROMPT
    elif mode == "dev":
        system_prompt = DEV_SYSTEM_PROMPT
    elif mode == "anime_game":
        system_prompt = ANIME_GAME_SYSTEM_PROMPT
    elif mode == "assistant":
        system_prompt = ASSISTANT_SYSTEM_PROMPT
    elif mode == "edu":
        system_prompt = EDU_SYSTEM_PROMPT
    else:
        system_prompt = GENERAL_SYSTEM_PROMPT

    reply = navx.generate(system_prompt, user_message)
    return {"reply": reply}
