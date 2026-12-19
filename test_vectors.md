# SHA-256 Test Vectors

Use these known SHA-256 outputs to check the hash function.

| Input text | Expected SHA-256 |
|---|---|
| *(empty string)* | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `abc` | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` |
| `Vishva` | `9ef8b322057b6ff960e3ebc049a123f857c75d1c2409b9c0f57c3fb832fd98ff` |

The Python `sha256()` function in `blockchain.py` uses UTF-8 encoding and hexadecimal output.
