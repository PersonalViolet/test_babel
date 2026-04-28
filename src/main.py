# This is a guess the number game.
import random
import gettext

lang = gettext.translation('messages', localedir='locales', languages=['zh_CN'], fallback=True)
lang.install()

_ = lang.gettext

guessesTaken = 0

print(_("Welcome to the game, Human"))  # 新增的翻译内容
print(_( "Hello Human! What is your name?" ))   # 已修改的翻译内容
myName = input()

number = random.randint(1, 20)
print(_( 'Well, %s, I am thinking of a number between 1 and 20.' ) % (myName))

while guessesTaken < 6:
    print(_( 'Take a guess.' ))
    guess = input()
    guess = int(guess)

    guessesTaken = guessesTaken + 1

    if guess < number:
        print(_( 'Your guess is too low.' ))

    if guess > number:
        print(_( 'Your guess is too high.' ))

    if guess == number:
        break

if guess == number:
    guessesTaken = str(guessesTaken)
    print(_( 'Good job, %s! You guessed my number in %s guesses!' ) % (myName, guessesTaken))

if guess != number:
    number = str(number)
    print(_( 'Nope. The number I was thinking of was %s.' ) % (number))