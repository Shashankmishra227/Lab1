
def length_of_longest_substring(s: str) -> int:
    """
    Returns the length of the longest substring without repeating characters.

    Sliding Window + HashMap approach:
    - 'last_seen' maps each character to the last index it was seen at.
    - 'left' is the start of the current valid window.
    - For each 'right' (end of window), if the character was seen within
      the current window, move 'left' to one past the previous index of that character.
    - Update the maximum window length as we go.

    Time Complexity: O(n)
    Space Complexity: O(min(n, k)) where k is the size of the character set.
    """
    last_seen = {}   # char -> last index where it appeared
    left = 0         # start of the current window
    max_len = 0      # best (maximum) window length found

    for right, ch in enumerate(s):
        if ch in last_seen:
            # If 'ch' was seen and is inside the current window,
            # move 'left' just past its previous occurrence.
            # Note: max() prevents 'left' from moving backward.
            left = max(left, last_seen[ch] + 1)

        # Record/update the last seen index of 'ch'
        last_seen[ch] = right

        # Window is [left, right]; length is (right - left + 1)
        current_len = right - left + 1
        max_len = max(max_len, current_len)

    return max_len


# --------- Quick tests ---------
if __name__ == "__main__":
    tests = [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("", 0),
        ("dvdf", 3),       # "vdf"
        ("abba", 2),       # "ab" or "ba"
        ("tmmzuxt", 5),    # "mzuxt"
        ("a", 1),
        ("au", 2),
        (" ", 1),
        ("anviaj", 5),     # "nviaj"
    ]

    for s, expected in tests:
        got = length_of_longest_substring(s)
        print(f"s={s!r:10} -> {got} (expected {expected})",
              "OK" if got == expected else "FAIL")
