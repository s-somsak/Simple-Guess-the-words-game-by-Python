#pseudo-code

#ตัวแปรที่ระบุสถานะของเกม
score = 0
lives = 3
words = ['Albert Einstein', 'Isaac Newton', 'Galileo Galilei']

#ถ้ายังมีคำให้ทายอยู่และพลังชีวิตยังเหลืออยู่ = เล่นต่อไป
while (ยังมีคำให้ทาย) and (พลังชีวิตยังเหลือ):
    #สุ่มคำจาก words และดึงคำออกจาก list
    secret_word = คำที่สุ่ม
    clue = ['?','?','?',...] จำนวนเท่ากับตัวอักษรของ secret_word

    #ตราบใดที่ยังทายไม่เสร็จและพลังชีวิตยังไม่หมด
    while ยังทายไม่เสร็จ:
        print(clue)
        print('พลังชีวิตเหลือ: ' + lives)
        guess = input('ทายตัวอักษร: ')

        #เช็คว่าตัวอักษรที่หายตรงกับ secret_word หรือไม่
        if guess in secret_word:
            win = update_clue(guess, secret_word, clue)
            if win:
                print('ยินดีด้วย! คุณทายถูก! คำนั้นคือ: ' + secret_word)
                score = score + 1
                print('Score: ' + score)
                break

        else: #ถ้าที่ guess มาไม่ได้อยู่ใน secret_word
            print('ยังไม่ถูก! พลังชีวิต -1')
            lives = lives - 1
            if lives == 0:
                print('คุณแพ้แล้ว เนื่องจากพลังชีวิตหมด! คำนั้นคือ: ' + secret_word)
                break

print('Final score: ' + score)
print('Game end!')