import tkinter as tk

# 계산 함수
def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# 메인 창 생성
root = tk.Tk()
root.title("계산기")
root.geometry("300x400")
root.resizable(False, False)

# 입력창
entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="ridge", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# 버튼 프레임
frame = tk.Frame(root)
frame.pack()

# 버튼 배치
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")

    for btn in row:
        action = lambda x=btn: calculate() if x == '=' else click(x)

        tk.Button(
            row_frame,
            text=btn,
            font=("Arial", 18),
            command=action,
            width=5,
            height=2
        ).pack(side="left", expand=True, fill="both")

# Clear 버튼
tk.Button(
    root,
    text="C",
    font=("Arial", 18),
    bg="red",
    fg="white",
    command=clear
).pack(fill="both", padx=10, pady=10)

# 실행
root.mainloop()
