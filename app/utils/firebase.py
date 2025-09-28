from app.config import settings

_initialized = False
try:
    if settings.FIREBASE_CREDENTIALS_JSON_PATH:
        import firebase_admin
        from firebase_admin import credentials
        cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS_JSON_PATH)
        firebase_admin.initialize_app(cred)
        _initialized = True
except Exception:
    _initialized = False

def verify_google_id_token(id_token: str) -> dict | None:
    if not _initialized:
        return None
    from firebase_admin import auth
    try:
        decoded = auth.verify_id_token(id_token)
        return decoded
    except Exception:
        return None
