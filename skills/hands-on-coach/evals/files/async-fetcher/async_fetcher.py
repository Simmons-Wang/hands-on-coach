import asyncio

async def fetch_item(item_id):
    await asyncio.sleep(0.01)
    return {"id": item_id, "status": "ok"}

async def main():
    result = fetch_item(42)
    print(result["status"])

if __name__ == "__main__":
    asyncio.run(main())
