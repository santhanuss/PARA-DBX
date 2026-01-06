from concurrent.futures import ProcessPoolExecutor
import time

def process_chunk(chunk_id, data):
    print(f"Processing chunk {chunk_id}")
    time.sleep(1)
    return sum(data)

if __name__ == "__main__":
    data_chunks = {
        1: list(range(0, 1000)),
        2: list(range(1000, 2000)),
        3: list(range(2000, 3000)),
        4: list(range(3000, 4000)),
    }

    with ProcessPoolExecutor() as executor:
        futures = [
            executor.submit(process_chunk, cid, chunk)
            for cid, chunk in data_chunks.items()
        ]

        results = [f.result() for f in futures]

    print("Final Result:", sum(results))
