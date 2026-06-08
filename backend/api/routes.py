from fastapi import APIRouter

router = APIRouter()


@router.get("/")

def home():

    return {

        "project":
        "Melsenti",

        "status":
        "running"
    }


@router.get("/health")

def health():

    return {

        "health":
        "ok"
    }