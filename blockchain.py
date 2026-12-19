import hashlib
import json
import time
from dataclasses import dataclass, asdict
from typing import List


def sha256(text: str) -> str:
    """Return the SHA-256 hexadecimal digest of text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass
class Block:
    index: int
    timestamp: float
    data: str
    previous_hash: str
    nonce: int = 0
    hash: str = ""

    def calculate_hash(self) -> str:
        # Stable JSON serialization makes the same block produce the same hash.
        payload = {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
        }
        return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")))

    def mine(self, difficulty: int) -> None:
        """Find a nonce so the hash starts with `difficulty` zeroes."""
        target = "0" * difficulty
        self.nonce = 0
        while True:
            self.hash = self.calculate_hash()
            if self.hash.startswith(target):
                return
            self.nonce += 1


class Blockchain:
    def __init__(self, difficulty: int = 3):
        if not 1 <= difficulty <= 6:
            raise ValueError("Difficulty must be between 1 and 6 for this demo.")
        self.difficulty = difficulty
        self.chain: List[Block] = [self.create_genesis_block()]

    def create_genesis_block(self) -> Block:
        block = Block(0, time.time(), "Genesis Block", "0")
        block.mine(self.difficulty)
        return block

    def add_block(self, data: str) -> Block:
        previous = self.chain[-1]
        block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            data=data,
            previous_hash=previous.hash,
        )
        block.mine(self.difficulty)
        self.chain.append(block)
        return block

    def is_valid(self) -> bool:
        """Check hashes, proof of work, indexes and previous-hash links."""
        if not self.chain:
            return False

        for i, block in enumerate(self.chain):
            if block.hash != block.calculate_hash():
                return False
            if not block.hash.startswith("0" * self.difficulty):
                return False
            if i == 0:
                if block.previous_hash != "0" or block.index != 0:
                    return False
            else:
                previous = self.chain[i - 1]
                if block.index != i:
                    return False
                if block.previous_hash != previous.hash:
                    return False
        return True

    def print_chain(self) -> None:
        for block in self.chain:
            print(f"\nBlock #{block.index}")
            print(f"  Data         : {block.data}")
            print(f"  Previous hash: {block.previous_hash}")
            print(f"  Nonce        : {block.nonce}")
            print(f"  Hash         : {block.hash}")


def timing_demo():
    print("\nPROOF-OF-WORK TIMING")
    print("Difficulty | Time (seconds) | Nonce")
    print("-----------------------------------")
    for difficulty in (3, 4, 5):
        block = Block(1, time.time(), f"Timing test difficulty {difficulty}", "0")
        start = time.perf_counter()
        block.mine(difficulty)
        elapsed = time.perf_counter() - start
        print(f"{difficulty:^10} | {elapsed:^14.6f} | {block.nonce}")


if __name__ == "__main__":
    print("VIRTUALWORKS - TASK 1: MINI BLOCKCHAIN")
    chain = Blockchain(difficulty=3)

    chain.add_block("Vishva sent Rs.100 to Ravi")
    chain.add_block("Ravi sent Rs.50 to Kumar")

    chain.print_chain()
    print("\nBlockchain valid?", chain.is_valid())

    print("\nTAMPER TEST")
    chain.chain[1].data = "Vishva sent Rs.9000 to Ravi"
    print("After changing block data, valid?", chain.is_valid())

    timing_demo()
