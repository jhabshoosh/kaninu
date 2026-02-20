from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.tables import Chain, DeliveryFee

CHAINS = [
    {
        "chain_id": "7290027600007",
        "name_he": "שופרסל",
        "name_en": "Shufersal",
        "data_provider": "shufersal_direct",
    },
    {
        "chain_id": "7290058140886",
        "name_he": "רמי לוי",
        "name_en": "Rami Levy",
        "data_provider": "cerberus",
    },
    {
        "chain_id": "7290873255550",
        "name_he": "טיב טעם",
        "name_en": "Tiv Taam",
        "data_provider": "cerberus",
    },
    {
        "chain_id": "7290696200003",
        "name_he": "ויקטורי",
        "name_en": "Victory",
        "data_provider": "cerberus",
    },
]

DELIVERY_FEES = {
    "7290027600007": {  # Shufersal
        "standard_fee": 29.90,
        "minimum_order": None,
        "free_delivery_threshold": None,
        "self_pickup_fee": 15.00,
        "notes": None,
    },
    "7290058140886": {  # Rami Levy
        "standard_fee": 29.90,
        "minimum_order": None,
        "free_delivery_threshold": None,
        "self_pickup_fee": None,
        "notes": "2-hour express delivery available in Tel Aviv",
    },
    "7290873255550": {  # Tiv Taam
        "standard_fee": 29.90,
        "minimum_order": 300.00,
        "free_delivery_threshold": 750.00,
        "self_pickup_fee": 15.00,
        "notes": "Delivers on Shabbat and holidays",
    },
    "7290696200003": {  # Victory
        "standard_fee": 29.90,
        "minimum_order": 250.00,
        "free_delivery_threshold": None,
        "reduced_fee_threshold": 750.00,
        "reduced_fee": 15.00,
        "self_pickup_fee": 12.00,
        "notes": "Free delivery on Sundays (promotional, verify if still active)",
    },
}

NOW = datetime(2026, 2, 20, tzinfo=UTC)


async def seed_chains_and_fees(session: AsyncSession) -> None:
    """Seed chains and delivery fees if they don't exist yet."""
    result = await session.execute(select(Chain).limit(1))
    if result.scalar_one_or_none() is not None:
        return  # Already seeded

    chain_map: dict[str, Chain] = {}
    for data in CHAINS:
        chain = Chain(**data)
        session.add(chain)
        chain_map[data["chain_id"]] = chain

    await session.flush()  # Populate chain IDs

    for chain_gid, fee_data in DELIVERY_FEES.items():
        chain = chain_map[chain_gid]
        fee = DeliveryFee(
            chain_id=chain.id,
            last_verified=NOW,
            **fee_data,
        )
        session.add(fee)

    await session.commit()
