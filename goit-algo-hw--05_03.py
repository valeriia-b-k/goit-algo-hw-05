import timeit


def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(main_string, pattern):
    if pattern == "":
        return 0

    M = len(pattern)
    N = len(main_string)

    lps = compute_lps(pattern)

    i = j = 0

    while i < N:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j

    return -1


def build_shift_table(pattern):
    table = {}
    length = len(pattern)

    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1

    table.setdefault(pattern[-1], length)
    return table


def boyer_moore_search(text, pattern):
    if pattern == "":
        return 0

    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i

        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))

    return -1


def polynomial_hash(s, base=256, modulus=101):
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value


def rabin_karp_search(main_string, substring):
    if substring == "":
        return 0

    substring_length = len(substring)
    main_string_length = len(main_string)

    if substring_length > main_string_length:
        return -1

    base = 256
    modulus = 101

    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)

    h_multiplier = pow(base, substring_length - 1) % modulus

    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i:i + substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(main_string[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(main_string[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1


def pick_existing_substring(text, length=30):
    if len(text) <= length:
        return text
    start = len(text) // 2
    return text[start:start + length]


def pick_fake_substring(text):
    return "__FAKE_SUBSTRING__" + str(len(text)) + "__xyz__"


def measure(func, text, pattern, repeats=5):
    return min(timeit.repeat(lambda: func(text, pattern), repeat=repeats, number=1))


def benchmark_text(title, text):
    existing = pick_existing_substring(text, 30)
    fake = pick_fake_substring(text)

    algorithms = [
        ("Boyer–Moore", boyer_moore_search),
        ("KMP", kmp_search),
        ("Rabin–Karp", rabin_karp_search),
    ]

    print("\n" + "=" * 40)
    print(title)
    print("Existing substring:", repr(existing))

    times_existing = {}
    for name, func in algorithms:
        t = measure(func, text, existing)
        times_existing[name] = t
        print(f"{name:12s}: {t:.6f} s")
    best_exist = min(times_existing, key=times_existing.get)
    print("Fastest (existing):", best_exist)

    print("\nFake substring:", repr(fake))
    times_fake = {}
    for name, func in algorithms:
        t = measure(func, text, fake)
        times_fake[name] = t
        print(f"{name:12s}: {t:.6f} s")
    best_fake = min(times_fake, key=times_fake.get)
    print("Fastest (fake):", best_fake)

    return times_existing, times_fake


def main():
    file1 = "article1.txt"
    file2 = "article2.txt"

    try:
        with open(file1, "r", encoding="utf-8", errors="ignore") as f:
            text1 = f.read()

        with open(file2, "r", encoding="utf-8", errors="ignore") as f:
            text2 = f.read()

    except FileNotFoundError:
        print("Не знайдено article1.txt або article2.txt.")
        print("✅ Завантаж файли зі статтями і перейменуй їх у article1.txt та article2.txt.")
        return

    ex1, fk1 = benchmark_text("Article 1", text1)
    ex2, fk2 = benchmark_text("Article 2", text2)

    print("\n" + "=" * 40)
    print("Overall (sum for both texts)")

    total_existing = {}
    total_fake = {}
    for algo_name in ex1:
        total_existing[algo_name] = ex1[algo_name] + ex2[algo_name]
        total_fake[algo_name] = fk1[algo_name] + fk2[algo_name]

    best_total_exist = min(total_existing, key=total_existing.get)
    best_total_fake = min(total_fake, key=total_fake.get)

    print("\nExisting total:")
    for k in total_existing:
        print(f"{k:12s}: {total_existing[k]:.6f} s")
    print("Fastest overall (existing):", best_total_exist)

    print("\nFake total:")
    for k in total_fake:
        print(f"{k:12s}: {total_fake[k]:.6f} s")
    print("Fastest overall (fake):", best_total_fake)


if __name__ == "__main__":
    main()
