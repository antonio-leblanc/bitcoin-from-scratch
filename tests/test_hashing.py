from bitcoin_from_scratch.hashing import sha256


def test_same_input_gives_same_hash():
    assert sha256("antonio") == sha256("antonio")


def test_output_is_always_64_hex_characters():
    for text in ["", "a", "a much longer sentence about Bitcoin" * 100]:
        assert len(sha256(text)) == 64


def test_one_letter_changes_everything():
    assert sha256("antonio") != sha256("Antonio")


# Your turn: write a test that proves the hash of a known text matches
# a value you computed somewhere else (e.g. `echo -n "hello" | sha256sum`).
