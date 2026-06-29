from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.repositories.user_repository import (
    get_user_by_email,
    create_user
)


def register_user(
    db: Session,
    name: str,
    email: str,
    password: str
):
    existing_user = get_user_by_email(
        db,
        email
    )

    if existing_user:
        raise ValueError(
            "User already exists"
        )

    hashed_password = hash_password(
        password
    )

    return create_user(
        db,
        name,
        email,
        hashed_password
    )


def login_user(
    db: Session,
    email: str,
    password: str
):
    user = get_user_by_email(
        db,
        email
    )

    if not user:
        raise ValueError(
            "Invalid credentials"
        )

    if not verify_password(
        password,
        user.password_hash
    ):
        raise ValueError(
            "Invalid credentials"
        )

    token = create_access_token(
        {"sub": str(user.id)}
    )

    return token