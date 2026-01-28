import tkinter as tk
import winsound  # 소리 출력을 위한 모듈 (Windows 전용)



"""
Tkinter를 이용해 가상 피아노 키보드를 생성하고
마우스 및 키보드 입력으로 소리를 재생한다.
"""
# Virtual keyboard UI
def draw_keyboard():
    root = tk.Tk()
    root.title("Keyboard")


    window_width = 600
    window_height = 300
    root.geometry(f"{window_width}x{window_height}")  # [폭]x[높이]+[x좌표]+[y좌표]
    root.configure(bg="black")


    title_label = tk.Label(root, text="Virtual Keyboard", font=("Arial", 16), bg="white")
    title_label.pack(pady=10)



    # 건반 전체 (버튼 구현)
    def on_key_press(note, frequency):
        print(f"Key {note} pressed!")  # 콘솔 확인
        winsound.Beep(frequency, 300)  # 주파수/음 지속 시간 설정(ms)
																			 # 비프음 재생  


    # 흰 건반
    white_keys = []
    key_width = 40   #흰 건반 폭
    key_height = 120  #흰 건반 길이
    keyboard_start_x = (window_width - (10 * key_width)) // 2  #가운데로 정렬
    keyboard_start_y = (window_height - key_height) // 2

    
    # 기준 주파수: 4A(4옥타브 라) = 440Hz
    white_key_frequencies = [262, 294, 330, 349, 392, 440, 494, 523, 587, 659] 
    for i in range(10):  # 흰 건반 10개 생성[C,D,E,F,G,A,B,C,D,E]
        key = tk.Button(root, bg="white", activebackground="lightgray", relief="raised",
                        command=lambda n=i: on_key_press(f"White {n+1}", white_key_frequencies[n]))
        key.place(x=keyboard_start_x + i * key_width, y=keyboard_start_y, width=key_width, height=key_height)
        white_keys.append(key)

		# 검은 건반
    black_key_positions = [0, 1, 3, 4, 5, 7, 8]  # 검은 건반 위치(예) 0 -> 흰 건반 0과 1사이
    black_key_frequencies = [277, 311, 370, 415, 466, 554, 622]  # 검은 건반 주파수
    black_keys = []
    black_key_width = 30  #검은 건반 폭
    black_key_height = 80  #검은 건반 길이
    
    for i, pos in enumerate(black_key_positions): # 검은 건반 7개 생성 
        key = tk.Button(root, bg="black", activebackground="gray", relief="raised",
                        command=lambda n=i: on_key_press(f"Black {n+1}", black_key_frequencies[n]))
        key.place(x=keyboard_start_x + pos * key_width + (key_width - black_key_width // 2),
            y=keyboard_start_y, width=black_key_width, height=black_key_height)
        black_keys.append(key)


    # 컴퓨터 키보드로 직접 연주 가능하도록 매핑
    key_mapping = {
        "a": (white_keys[0], white_key_frequencies[0]),
        "s": (white_keys[1], white_key_frequencies[1]),
        "d": (white_keys[2], white_key_frequencies[2]),
        "f": (white_keys[3], white_key_frequencies[3]),
        "g": (white_keys[4], white_key_frequencies[4]),
        "h": (white_keys[5], white_key_frequencies[5]),
        "j": (white_keys[6], white_key_frequencies[6]),
        "k": (white_keys[7], white_key_frequencies[7]),
        "l": (white_keys[8], white_key_frequencies[8]),
        "semicolon": (white_keys[9], white_key_frequencies[9]),
        "w": (black_keys[0], black_key_frequencies[0]),
        "e": (black_keys[1], black_key_frequencies[1]),
        "t": (black_keys[2], black_key_frequencies[2]),
        "y": (black_keys[3], black_key_frequencies[3]),
        "u": (black_keys[4], black_key_frequencies[4]),
        "o": (black_keys[5], black_key_frequencies[5]),
        "p": (black_keys[6], black_key_frequencies[6]),
    }


    def on_key(event):
        key = event.keysym.lower()
        if key in key_mapping:
            button, frequency = key_mapping[key]
            button.config(bg="gray")  # 버튼 색상 변경
            winsound.Beep(frequency, 300)  # 소리 출력(simple tone)
            root.after(100, lambda: button.config(bg="white" if button in white_keys else "black"))  # 색상 복원


    root.bind("<KeyPress>", on_key) #키보드 이벤트 바인딩
    root.focus_force()

    # tkinter 루프 실행
    root.mainloop() 
    
#실행
draw_keyboard()