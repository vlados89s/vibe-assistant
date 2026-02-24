import datetime
import random

def show_help():
    print("Команды:")
    print("- время")
    print("- шутка")
    print("- выход")
    print("- количество сообщений")

jokes = [
    "Почему программисты любят ночь? Потому что меньше багов видно.",
    "Python — это когда читается как английский, а работает как магия.",
    "Я не ленивый, я оптимизирован."
]

message = 0

print("Вайб-помощник запущен. Напиши 'help'.")

while True:
    user_input = input("> ").lower()

    message += 1

    if user_input == "help":
        show_help()

    elif user_input == "время":
        now = datetime.datetime.now()
        print("Сейчас:", now.strftime("%H:%M:%S"))

    elif user_input == "шутка":
        print(random.choice(jokes))

    elif user_input == "количество сообщений":
        print("Вы отправили ", message, " сообщений")

    elif user_input == "выход":
        print("Пока 👋")
        break

    else:
        print("Не понял команду. Напиши help.")
