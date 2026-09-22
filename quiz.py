import json
import random
import time
from datetime import datetime
from pathlib import Path


SCORE_FILE = Path("quiz_scores.json")
QUESTIONS_PER_QUIZ = 10

QUIZ_SETS = {
    "World Geography": {
        "questions": [
            "What is the capital city of Japan?",
            "Which is the largest continent by area?",
            "Which country has the largest population in the world?",
            "What is the longest river in South America?",
            "Which desert is the largest hot desert in the world?",
            "Which country is known as the Land of the Rising Sun?",
            "What is the smallest country in the world?",
            "Which ocean lies between Africa and Australia?",
            "Which mountain is the highest in the world above sea level?",
            "Which country is famous for the city of Venice?"
        ],
        "answers": [
            "Tokyo",
            "Asia",
            "India",
            "Amazon",
            "Sahara",
            "Japan",
            "Vatican City",
            "Indian Ocean",
            "Mount Everest",
            "Italy"
        ]
    },

    "History": {
        "questions": [
            "Who was the first President of the United States?",
            "Who discovered the sea route to India from Europe?",
            "In which year did World War II end?",
            "Who was known as the Iron Man of India?",
            "Which ancient civilization built the pyramids of Giza?",
            "Who was the first person to walk on the Moon?",
            "Which empire was ruled by Akbar?",
            "Who wrote the book 'The Discovery of India'?",
            "Which famous wall divided Berlin during the Cold War?",
            "Who was the first emperor of the Maurya Empire?"
        ],
        "answers": [
            "George Washington",
            "Vasco da Gama",
            "1945",
            "Sardar Patel",
            "Egyptian",
            "Neil Armstrong",
            "Mughal",
            "Jawaharlal Nehru",
            "Berlin Wall",
            "Chandragupta Maurya"
        ]
    },

    "India": {
        "questions": [
            "What is the capital of India?",
            "Who is known as the Father of the Nation in India?",
            "What is the national animal of India?",
            "What is the national flower of India?",
            "Which Indian state has the largest area?",
            "Which is the longest river in India?",
            "Who wrote the Indian national anthem?",
            "What is the currency of India?",
            "Which city is known as the Pink City of India?",
            "How many states are there in India?"
        ],
        "answers": [
            "Delhi",
            "Gandhi",
            "Tiger",
            "Lotus",
            "Rajasthan",
            "Ganga",
            "Tagore",
            "Rupee",
            "Jaipur",
            "28"
        ]
    },

    "Science & Nature": {
        "questions": [
            "What is the chemical symbol for oxygen?",
            "Which planet is closest to the Sun?",
            "What is the largest organ in the human body?",
            "How many bones are there in an adult human body?",
            "What is the process by which plants release water vapor?",
            "Which gas makes up most of Earth's atmosphere?",
            "What is the hardest natural substance on Earth?",
            "Which part of the plant absorbs water from the soil?",
            "What is the center of an atom called?",
            "Which animal is known as the fastest land animal?"
        ],
        "answers": [
            "O",
            "Mercury",
            "Skin",
            "206",
            "Transpiration",
            "Nitrogen",
            "Diamond",
            "Roots",
            "Nucleus",
            "Cheetah"
        ]
    },

    "Sports & Entertainment": {
        "questions": [
            "How many players are there in a cricket team?",
            "Which country won the FIFA World Cup in 2022?",
            "How many rings are there on the Olympic symbol?",
            "Which sport is associated with Wimbledon?",
            "Who is known as the God of Cricket in India?",
            "How many players are on the field for one football team during a match?",
            "Which sport uses a shuttlecock?",
            "What is the highest individual score possible with one dart in standard darts?",
            "Which film industry is commonly known as Bollywood?",
            "How many points is a three-point shot worth in basketball?"
        ],
        "answers": [
            "11",
            "Argentina",
            "5",
            "Tennis",
            "Sachin",
            "11",
            "Badminton",
            "60",
            "Hindi",
            "3"
        ]
    }
}


def load_scores():
    if not SCORE_FILE.exists():
        return []

    try:
        with SCORE_FILE.open("r", encoding="utf-8") as file:
            scores = json.load(file)
            return scores if isinstance(scores, list) else []
    except (json.JSONDecodeError, OSError):
        print("\nWarning: Could not read score history.")
        return []


def save_score(score):
    scores = load_scores()
    scores.append(score)

    try:
        with SCORE_FILE.open("w", encoding="utf-8") as file:
            json.dump(scores, file, indent=4)
        return True
    except OSError:
        return False


def clean_answer(answer):
    return " ".join(answer.strip().lower().split())


def show_time(seconds):
    minutes = int(seconds) // 60
    seconds = int(seconds) % 60
    return f"{minutes:02d}:{seconds:02d}"


def get_name():
    while True:
        name = input("Enter your name: ").strip()

        if name:
            return name

        print("Name cannot be empty.")


def get_performance(percent):
    if percent == 100:
        return "Perfect"
    if percent >= 80:
        return "Excellent"
    if percent >= 60:
        return "Good"
    if percent >= 40:
        return "Needs Improvement"
    return "Keep Practicing"


def ask_question(number, total, question, answer, start):
    print("\n" + "-" * 55)
    print(f"Question {number}/{total}")
    print(f"Time: {show_time(time.monotonic() - start)}")
    print("-" * 55)
    print(question)

    while True:
        user_answer = input("Your answer: ").strip()

        if user_answer:
            break

        print("Answer cannot be empty. Please try again.")

    if clean_answer(user_answer) == clean_answer(answer):
        print("✓ Correct!")
        return 1

    print("✗ Incorrect.")
    print(f"Correct answer: {answer}")
    return 0


def run_quiz(player_name):
    quiz_name = random.choice(list(QUIZ_SETS))
    quiz = QUIZ_SETS[quiz_name]

    pairs = list(zip(quiz["questions"], quiz["answers"]))
    random.shuffle(pairs)

    print("\n" + "=" * 55)
    print("QUIZ MASTER")
    print("=" * 55)
    print(f"Today's random quiz: {quiz_name}")
    print(f"Questions: {QUESTIONS_PER_QUIZ}")
    print("No multiple-choice options.")
    print("Timer: Count-up")
    print("=" * 55)

    input("Press Enter to start...")

    score = 0
    start = time.monotonic()

    for number, (question, answer) in enumerate(pairs, 1):
        score += ask_question(
            number,
            QUESTIONS_PER_QUIZ,
            question,
            answer,
            start,
        )

    elapsed = round(time.monotonic() - start, 2)
    percent = round((score / QUESTIONS_PER_QUIZ) * 100, 2)
    performance = get_performance(percent)
    now = datetime.now()

    result = {
        "name": player_name,
        "quiz": quiz_name,
        "score": score,
        "total": QUESTIONS_PER_QUIZ,
        "percentage": percent,
        "performance": performance,
        "time_taken_seconds": elapsed,
        "time_taken": show_time(elapsed),
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
    }

    print("\n" + "=" * 55)
    print("                    QUIZ RESULT")
    print("=" * 55)
    print(f"Player       : {player_name}")
    print(f"Quiz         : {quiz_name}")
    print(f"Score        : {score}/{QUESTIONS_PER_QUIZ}")
    print(f"Percentage   : {percent:.2f}%")
    print(f"Performance  : {performance}")
    print(f"Time Taken   : {show_time(elapsed)}")
    print(f"Completed    : {now.strftime('%d-%m-%Y %H:%M:%S')}")
    print("=" * 55)

    if save_score(result):
        print("Score saved to quiz_scores.json.")
    else:
        print("Could not save the score history.")


def show_history():
    scores = load_scores()

    print("\n" + "=" * 70)
    print("SCORE HISTORY")
    print("=" * 70)

    if not scores:
        print("No quiz attempts found.")
        return

    for number, score in enumerate(reversed(scores), 1):
        print(f"\nAttempt {number}")
        print(f"Name        : {score.get('name', 'Unknown')}")
        print(f"Quiz        : {score.get('quiz', 'Unknown')}")
        print(f"Score       : {score.get('score', 0)}/{score.get('total', 0)}")
        print(f"Percentage  : {score.get('percentage', 0)}%")
        print(f"Performance : {score.get('performance', 'Unknown')}")
        print(f"Time Taken  : {score.get('time_taken', 'Unknown')}")
        print(
            f"Date & Time : {score.get('date', 'Unknown')} "
            f"{score.get('time', '')}"
        )
        print("-" * 70)


def check_quizzes():
    for quiz_name, quiz in QUIZ_SETS.items():
        questions = quiz.get("questions", [])
        answers = quiz.get("answers", [])

        if len(questions) != QUESTIONS_PER_QUIZ:
            raise ValueError(
                f"{quiz_name} must contain exactly "
                f"{QUESTIONS_PER_QUIZ} questions."
            )

        if len(answers) != QUESTIONS_PER_QUIZ:
            raise ValueError(
                f"{quiz_name} must contain exactly "
                f"{QUESTIONS_PER_QUIZ} answers."
            )

        if len(questions) != len(answers):
            raise ValueError(
                f"{quiz_name} has a different number of questions and answers."
            )


def main():
    try:
        check_quizzes()
    except ValueError as error:
        print(f"\nQuiz data error: {error}")
        return

    print("=" * 55)
    print("QUIZ MASTER")
    print("=" * 55)

    player_name = get_name()

    while True:
        print("\n" + "=" * 55)
        print("MAIN MENU")
        print("=" * 55)
        print("1. Start Random Quiz")
        print("2. View Score History")
        print("3. Exit")
        print("=" * 55)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            run_quiz(player_name)
        elif choice == "2":
            show_history()
        elif choice == "3":
            print("\nThanks for playing Quiz Master!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
