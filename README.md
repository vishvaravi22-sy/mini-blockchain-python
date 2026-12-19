# VirtualWorks Blockchain Internship - Task 1
## Build a Mini Blockchain from Scratch (Python)

This project is an educational, local-only mini blockchain. It does not use real cryptocurrency or connect to a public network.

## Requirements
- Python 3.10 or newer (Python 3.13 is suitable)
- No extra Python packages are required

## Files
- `blockchain.py` - Block, Blockchain, SHA-256, Proof of Work, validation, tamper test and timing demo.
- `test_vectors.md` - SHA-256 reference test vectors.
- `timing_table.md` - Record the measured mining times for difficulty 3, 4 and 5.

## Run on Windows
1. Extract the ZIP file.
2. Open the extracted `virtualworks_task1_mini_blockchain` folder.
3. Click the File Explorer address bar, type `cmd`, and press Enter.
4. In the Command Prompt, run:

   `python blockchain.py`

The program creates a genesis block, adds two transaction blocks, checks validity, changes one block's data to demonstrate tampering, and measures proof-of-work time for difficulties 3, 4 and 5.

## What to observe
- Each block stores an index, timestamp, data, previous hash, nonce and current hash.
- SHA-256 converts the block contents into a 64-character hexadecimal hash.
- Proof of Work changes the nonce until the hash begins with the required number of zeroes.
- `is_valid()` checks each block's hash, proof of work, index and link to the previous block.
- After the tamper test, validation should print `False`, because the stored hash no longer matches the changed block data.

## Timing experiment
Run the program several times. Copy the times printed under `PROOF-OF-WORK TIMING` into `timing_table.md`. Mining time varies by computer and run; difficulty 5 should generally take longer than difficulty 3.

## Immutability explanation
A block's data is included in its hash. If someone changes the data, the calculated hash changes and no longer matches the stored hash. The next block also stores the previous block's hash, so changing an earlier block breaks the chain link. This makes tampering detectable. A real distributed blockchain has additional consensus and network mechanisms; this is a learning demonstration only.

## Safety
Use only local/test environments. Do not use real cryptocurrency, and never share or commit a private key or recovery phrase.
