import asyncio

from app_full.infrastructure.persistence import (
    tables,  # noqa: F401  ensure models imported
)
from app_full.infrastructure.persistence.database import Base, engine


async def main() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


if __name__ == "__main__":
    asyncio.run(main())
