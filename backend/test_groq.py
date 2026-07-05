from app.services.model_router import ModelRouter

router = ModelRouter()

response = router.generate(
    "Return ONLY this JSON: {\"status\":\"ok\"}"
)

print(response)