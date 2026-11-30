# 01 — Hash

Code: [`hashing.py`](../src/bitcoin_from_scratch/hashing.py) · Tests: [`test_hashing.py`](../tests/test_hashing.py)

## What is a hash?

A hash function converts any input into a fixed-size fingerprint (64 hex characters for SHA-256).

## The four properties

1. Deterministic: the same input always gives the same output.
2. Avalanche effect: changing one character changes the whole hash.
3. One-way: you can't get the original text back from the hash.
4. Collision-resistant: it's practically impossible to find two different inputs with the same hash.

## Why does Bitcoin need it?

Bitcoin hashes transaction data and stores the hash. If anyone changes a transaction later, the hash no longer matches, so the change is detected. The hash alone doesn't prevent tampering (you could just recompute it); that's what chaining blocks solves (lesson 02).

## Something that surprised me

Collisions do exist (infinite inputs, finite outputs), but nobody can find one.
