import os
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
import google_auth_oauthlib.flow
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime, timedelta

from app.api import deps
from app.db.models import User
from app.core.config import settings

router = APIRouter()

# Allow HTTP for OAuth during local development
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'

CLIENT_SECRETS_FILE = None
# Since we don't have a credentials.json file, we'll build the client config dynamically from settings.
CLIENT_CONFIG = {
    "web": {
        "client_id": settings.GOOGLE_CLIENT_ID,
        "project_id": "sidekick-calendar",
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "client_secret": settings.GOOGLE_CLIENT_SECRET,
        "redirect_uris": [] # We will set this dynamically
    }
}

SCOPES = ['https://www.googleapis.com/auth/calendar.events']

from jose import jwt, JWTError
from app.schemas.user import TokenPayload

@router.get("/login")
async def google_login(request: Request, token: str, db: AsyncSession = Depends(deps.get_db)):
    """Initiates the Google OAuth flow"""
    try:
        payload = jwt.decode(
            token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM]
        )
        token_data = TokenPayload(**payload)
        result = await db.execute(select(User).where(User.id == token_data.sub))
        current_user = result.scalars().first()
        if not current_user:
            raise HTTPException(status_code=404, detail="User not found")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    flow = google_auth_oauthlib.flow.Flow.from_client_config(
        CLIENT_CONFIG,
        scopes=SCOPES
    )
    redirect_uri = str(request.url_for("google_callback"))
    # ensure it uses http for local dev
    if redirect_uri.startswith("https://localhost") or redirect_uri.startswith("https://127.0.0.1"):
        redirect_uri = redirect_uri.replace("https://", "http://")
    flow.redirect_uri = redirect_uri

    authorization_url, state = flow.authorization_url(
        access_type='offline',
        include_granted_scopes='true',
        prompt='consent' # Force consent to ensure we get a refresh token
    )

    # We need to pass the user ID and code_verifier through the state parameter so we know who logged in during callback
    # The state should ideally be a signed JWT, but for simplicity we encode them in the state
    custom_state = f"{current_user.id}::{state}::{flow.code_verifier}"
    
    # Actually, flow.authorization_url lets us set state.
    # We will override state or just append to it.
    authorization_url, _ = flow.authorization_url(
        access_type='offline',
        include_granted_scopes='true',
        prompt='consent',
        state=custom_state
    )

    return RedirectResponse(authorization_url)


@router.get("/callback")
async def google_callback(request: Request, state: str, code: str, db: AsyncSession = Depends(deps.get_db)):
    """Handles the OAuth callback from Google"""
    try:
        user_id_str, original_state, code_verifier = state.split("::", 2)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid state parameter")

    flow = google_auth_oauthlib.flow.Flow.from_client_config(
        CLIENT_CONFIG,
        scopes=SCOPES,
        state=original_state
    )
    redirect_uri = str(request.url_for("google_callback"))
    if redirect_uri.startswith("https://localhost") or redirect_uri.startswith("https://127.0.0.1"):
        redirect_uri = redirect_uri.replace("https://", "http://")
    flow.redirect_uri = redirect_uri

    # The authorization response URL needs the original state for verification
    # But since we manipulated the state string, we need to pass a mocked URL
    # Or simply fetch the token directly
    flow.code_verifier = code_verifier
    try:
        flow.fetch_token(code=code)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to fetch token: {e}")

    credentials = flow.credentials
    
    # Save tokens to database
    result = await db.execute(select(User).where(User.id == user_id_str))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    user.google_access_token = credentials.token
    if credentials.refresh_token:
        user.google_refresh_token = credentials.refresh_token
        
    if credentials.expiry:
        # credentials.expiry is a datetime object
        user.google_token_expiry = credentials.expiry
        
    await db.commit()

    # Redirect back to frontend profile page
    return RedirectResponse(url="http://localhost:5173/profile?google_sync=success")
