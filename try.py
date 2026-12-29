import asyncio

async def fetch_data(name):
    print(f"{name} started")
    await asyncio.sleep(3)
    print(f"{name} finished")

async def main():
    await asyncio.gather(
        fetch_data("Task 1"),
        fetch_data("Task 2"),
        fetch_data("Task 3")
    )

asyncio.run(main())