from sqlalchemy.ext.asyncio import AsyncSession

from models.user import User

async def register_user(db:AsyncSession, user: User):
    user =User(email=user.email, password=hash_password(password))
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

async def login_user(db: AsyncSession, user: User):
    user = await db.get(User, user.email)
    if not user or not verify_password(password,user.password):
        return None
    return create_access_token(user.id)