import jwt
import hashlib
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from sqlalchemy.orm import Session
from config.settings import settings
from database.models import RefreshToken, generate_uuid

def create_access_token(payload: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """Generate short-lived JWT access token with user claims."""
    to_encode = payload.copy()
    now = datetime.utcnow()
    expire = now + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"iat": now, "exp": expire})
    return jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)

def decode_access_token(token: str) -> Optional[Dict[str, Any]]:
    """Decode and validate access token signature and expiration."""
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except jwt.PyJWTError:
        return None

def hash_token(token: str) -> str:
    """Generate SHA256 hash for database token index matching."""
    return hashlib.sha256(token.encode("utf-8")).hexdigest()

def create_refresh_token(user_id: str, db: Session) -> str:
    """Generate refresh token string, hash it, and persist to database."""
    now = datetime.utcnow()
    expire = now + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    
    # Raw token string containing random UUID
    raw_token = f"ref_{user_id}_{generate_uuid()}_{int(now.timestamp())}"
    token_hash = hash_token(raw_token)

    db_refresh = RefreshToken(
        id=generate_uuid(),
        user_id=user_id,
        token_hash=token_hash,
        is_revoked=False,
        expires_at=expire,
        created_at=now,
    )
    db.add(db_refresh)
    db.commit()
    return raw_token

def verify_refresh_token(raw_token: str, db: Session) -> Optional[str]:
    """Verify refresh token in DB, return user_id if valid and not revoked."""
    token_hash = hash_token(raw_token)
    db_token = db.query(RefreshToken).filter(RefreshToken.token_hash == token_hash).first()
    
    if not db_token:
        return None
    if db_token.is_revoked or db_token.expires_at < datetime.utcnow():
        return None
        
    return db_token.user_id

def revoke_refresh_token(raw_token: str, db: Session) -> bool:
    """Revoke a refresh token."""
    token_hash = hash_token(raw_token)
    db_token = db.query(RefreshToken).filter(RefreshToken.token_hash == token_hash).first()
    if db_token:
        db_token.is_revoked = True
        db.commit()
        return True
    return False
