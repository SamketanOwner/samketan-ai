import asyncio

from apify import Actor
from matching import dedupe_leads


def records(payload, field):
    rows = payload.get(field, [] if field == "existing" else None)
    if not isinstance(rows, list):
        raise ValueError(f"{field} must be an array")
    for index, row in enumerate(rows):
        name = row.get("company") if isinstance(row, dict) else None
        if not isinstance(name, str) or not any(ch.isalnum() for ch in name):
            raise ValueError(f"{field}[{index}] requires a company name")
    return rows


async def main():
    async with Actor:
        payload = await Actor.get_input() or {}
        fresh, _ = dedupe_leads(records(payload, "leads"), records(payload, "existing"))
        for start in range(0, len(fresh), 100):
            await Actor.push_data(fresh[start:start + 100])


if __name__ == "__main__":
    asyncio.run(main())
