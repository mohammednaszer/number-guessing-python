
import random

class NumberGuessingGame:
    high_score = {"name": "", "score": 0} #this is class attribute is subscribe with all object

    DIFFICULTY = {
        "1": ("سهل",   1,  100, 10),
        "2": ("متوسط", 1,  100,  7),
        "3": ("صعب",   1,  100,  4),
    }

    def __init__(self, difficulty="2"):
        name, min_num, max_num, self.max_attempts = self.DIFFICULTY[difficulty]
        self.secret_number = random.randint(min_num, max_num)
        self.attempts = 0
        self.score = 0
        print(f"\n مستوى: {name} | المحاولات المتاحة: {self.max_attempts}")
        print(f" خمّن رقم من {min_num} لـ {max_num}\n")

    def hint(self, number):
        hints = []
        if abs(number - self.secret_number) > 30:
            hints.append("بعيد جداً ")
        elif abs(number - self.secret_number) > 10:
            hints.append("قريب شوية ")
        else:
            hints.append("قريب جداً 🔥")
        hints.append("فردي " if self.secret_number % 2 != 0 else "زوجي ")
        return " | ".join(hints)

    def guess(self, number):
        self.attempts += 1
        remaining = self.max_attempts - self.attempts

        if number > self.secret_number:
            print(f"⬇ كبير أوي! | {self.hint(number)} | متبقي: {remaining} محاولة")
            return "continue"
        elif number < self.secret_number:
            print(f"⬆ صغير أوي! | {self.hint(number)} | متبقي: {remaining} محاولة")
            return "continue"
        else:
            self.score = max(100 - (self.attempts - 1) * 10, 10)
            print(f"\n✅ صح! الرقم كان {self.secret_number}")
            print(f"🏆 نقاطك: {self.score} | في {self.attempts} محاولة")
            return "correct"

    def is_game_over(self):
        return self.attempts >= self.max_attempts

    @classmethod
    def update_high_score(cls, player_name, score):
        if score > cls.high_score["score"]:
            cls.high_score = {"name": player_name, "score": score}
            print(f" أعلى نتيجة جديدة! {player_name}: {score} نقطة")
        else:
            print(f" أعلى نتيجة: {cls.high_score['name']} بـ {cls.high_score['score']} نقطة")


def main():
    player_name = input("👤 اسمك: ").strip() or "لاعب"

    while True:
        print("\n--- اختار المستوى ---")
        print("1 - سهل  (10 محاولات)")
        print("2 - متوسط (7 محاولات)")
        print("3 - صعب   (4 محاولات)")
        difficulty = input("اختارك: ").strip()
        if difficulty not in ("1", "2", "3"):
            difficulty = "2"

        game = NumberGuessingGame(difficulty)

        while True:
            try:
                user_input = int(input(" تخمينك: "))
            except ValueError:
                print("⚠️  أدخل رقم صحيح!")
                continue

            result = game.guess(user_input)

            if result == "correct":
                NumberGuessingGame.update_high_score(player_name, game.score)
                break

            if game.is_game_over():
                print(f"\n خلصت المحاولات! الرقم كان {game.secret_number}")
                break

        again = input("\n تلعب تاني? (y/n): ").strip().lower()
        if again != "y":
            print(f"\n👋 شكراً {player_name}! أعلى نتيجة: {NumberGuessingGame.high_score['score']} نقطة")
            break


if __name__ == "__main__":
    main()