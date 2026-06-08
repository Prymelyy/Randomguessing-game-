import random
import time

# ─────────────────────────────────────────
#  CONFIGURATION
# ─────────────────────────────────────────
DIFFICULTIES = {
    "1": {"name": "Easy",   "min": 1, "max": 50,  "guesses": 10, "emoji": "🟢"},
    "2": {"name": "Medium", "min": 1, "max": 100, "guesses": 7,  "emoji": "🟡"},
    "3": {"name": "Hard",   "min": 1, "max": 200, "guesses": 6,  "emoji": "🔴"},
    "4": {"name": "Insane", "min": 1, "max": 500, "guesses": 5,  "emoji": "💀"},
}

# ─────────────────────────────────────────
#  DISPLAY HELPERS
# ─────────────────────────────────────────
def clear_line():
    print()

def banner():
    print("=" * 50)
    print("        🎲  N U M C R A C K  🎲")
    print("     Can you guess the secret number?")
    print("=" * 50)

def progress_bar(used, total, width=30):
    filled = int((used / total) * width)
    bar    = "█" * filled + "░" * (width - filled)
    pct    = int((used / total) * 100)
    color  = "🔥" if pct >= 70 else "⚡" if pct >= 40 else "✅"
    print(f"  Guesses used: [{bar}] {color} {used}/{total}")

def get_hint(guess, target, low, high):
    diff  = abs(guess - target)
    span  = high - low
    ratio = diff / span
    direction = "📈 Go HIGHER" if guess < target else "📉 Go LOWER"
    if ratio < 0.05:  return f"{direction}  — SCORCHING HOT 🔥🔥🔥"
    if ratio < 0.12:  return f"{direction}  — Very warm ♨️"
    if ratio < 0.25:  return f"{direction}  — Getting warm 🌡️"
    if ratio < 0.45:  return f"{direction}  — Lukewarm 🌊"
    return             f"{direction}  — Ice cold 🧊"

# ─────────────────────────────────────────
#  INPUT HELPERS
# ─────────────────────────────────────────
def get_int_input(prompt, low, high):
    while True:
        raw = input(prompt).strip()
        if raw.lstrip("-").isdigit():
            val = int(raw)
            if low <= val <= high:
                return val
            print(f"  ⚠️  Enter a number between {low} and {high}.")
        else:
            print("  ⚠️  That's not a valid number. Try again.")

def choose_difficulty():
    print("\n  Choose your difficulty:\n")
    for key, d in DIFFICULTIES.items():
        print(f"    [{key}] {d['emoji']}  {d['name']:<8}  "
              f"Range {d['min']}–{d['max']},  {d['guesses']} guesses")
    print()
    while True:
        choice = input("  Enter 1–4: ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("  ⚠️  Please enter 1, 2, 3, or 4.")

# ─────────────────────────────────────────
#  CORE GAME
# ─────────────────────────────────────────
def play_round(diff, streak):
    low, high      = diff["min"], diff["max"]
    max_guesses    = diff["guesses"]
    secret         = random.randint(low, high)
    history        = []

    clear_line()
    print(f"  {diff['emoji']} Difficulty : {diff['name']}")
    print(f"  🎯 Range      : {low} – {high}")
    print(f"  🔢 Guesses    : {max_guesses}")
    if streak:
        print(f"  🔥 Streak     : {streak}")
    print("-" * 50)

    for attempt in range(1, max_guesses + 1):
        remaining = max_guesses - attempt + 1
        print(f"\n  Guess #{attempt}  ({remaining} remaining)")
        progress_bar(attempt - 1, max_guesses)

        guess = get_int_input(f"\n  Your guess ({low}–{high}): ", low, high)

        if guess == secret:
            print("\n" + "=" * 50)
            print(f"  🏆  CRACKED IT!  The number was {secret}!")
            print(f"  ✅  Solved in {attempt} guess{'es' if attempt > 1 else ''}.")
            print("=" * 50)
            return True

        hint = get_hint(guess, secret, low, high)
        history.append((attempt, guess, hint))
        print(f"\n  💬 {hint}")

        # Show last 3 guesses as a mini log
        if len(history) > 1:
            print("\n  ── Recent guesses ──────────────────")
            for (n, g, h) in history[-3:]:
                print(f"    #{n:>2}  {g:>5}   {h}")
            print("  ────────────────────────────────────")

    # Out of guesses
    print("\n" + "=" * 50)
    print(f"  💔  GAME OVER!  The number was {secret}.")
    print(f"  Better luck next time!")
    print("=" * 50)
    return False

# ─────────────────────────────────────────
#  MAIN LOOP
# ─────────────────────────────────────────
def main():
    banner()
    streak     = 0
    wins       = 0
    losses     = 0

    while True:
        diff = choose_difficulty()
        won  = play_round(diff, streak)

        if won:
            streak += 1
            wins   += 1
        else:
            streak  = 0
            losses += 1

        # Stats summary
        print(f"\n  📊 Stats  |  Wins: {wins}  Losses: {losses}  "
              f"Streak: {'🔥 ' + str(streak) if streak else '—'}")

        # Play again?
        again = input("\n  Play again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("\n  Thanks for playing NUMCRACK! 🎲  Goodbye!\n")
            break
        clear_line()
        banner()

if __name__ == "__main__":
    main()
