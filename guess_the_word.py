import random

score = 0
lives = 3
words = ['minji', 'hanni', 'danielle', 'haerin', 'hyein']

def update_clue(guess, secret_word, clue):
    for i in range(len(secret_word)):
        # ถ้าทายตรงตัวไหน update clue ตรงตำแหน่งนั้น
        if guess == secret_word[i]:
            clue[i] = guess
    win = ''.join(clue) == secret_word
    return win # ทายจนไม่เหลือตัว '?' ใน clue แล้ว = True, ยังเหลือ = False

while (len(words) > 0) and (lives > 0):
    random.shuffle(words)
    secret_word = words.pop()
    clue = list('?' * len(secret_word))
    
    while True:
            print(clue)
            print('พลังชีวิตเหลือ: ' + str(lives))
            guess = input('ทายตัวอักษร: ')

            #เช็คว่าตัวอักษรที่หายตรงกับ secret_word หรือไม่
            if guess in secret_word:
                win = update_clue(guess, secret_word, clue)
                if win:
                    print('ยินดีด้วย! คุณทายถูก! คำนั้นคือ: ' + secret_word)
                    score = score + 1
                    print('Score: ' + str(score))
                    break # ทายคำนี้เสร็จแล้ว

            else: #ถ้าที่ guess มาไม่ได้อยู่ใน secret_word
                print('ยังไม่ถูก! พลังชีวิต -1')
                lives = lives - 1
                if lives == 0:
                    print('คุณแพ้แล้ว เนื่องจากพลังชีวิตหมด! คำนั้นคือ: ' + secret_word)
                    break # พลังชีวิตหมดแล้ว

print('Final score: ' + str(score))
print('Game end!')