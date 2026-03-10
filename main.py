import tkinter as tk


def analyze():
    data = text_numbers.get("1.0", tk.END).split()

    numbers = []
    for x in data:
        try:
            numbers.append(int(x))
        except ValueError:
            pass

    try:
        search = int(entry_search.get())
    except ValueError:
        result_label.config(text="Введіть правильне число")
        return

    found = search in numbers

    pos = 0
    neg = 0
    for n in numbers:
        if n > 0:
            pos += 1
        elif n < 0:
            neg += 1

    text = ""
    if found:
        text += f"Число {search} знайдено\n"
    else:
        text += f"Число {search} не знайдено\n"

    text += f"Додатніх чисел знайдено {pos}\n"
    text += f"Від'ємних чисел знайдено {neg}"

    result_label.config(text=text)


def main():
    global root, text_numbers, entry_search, result_label

    root = tk.Tk()
    root.title("Урок 49")
    root.geometry("400x450")

    label1 = tk.Label(
        root,
        text="Введіть список значень\n(кожне значення на новому рядку)"
    )
    label1.pack(pady=5)

    text_numbers = tk.Text(root, height=10, width=30)
    text_numbers.pack(pady=5)

    label2 = tk.Label(root, text="Введіть число яке шукаємо")
    label2.pack(pady=5)

    entry_search = tk.Entry(root)
    entry_search.pack(pady=5)

    btn = tk.Button(root, text="Аналізувати", command=analyze)
    btn.pack(pady=10)

    result_label = tk.Label(root, text="", justify="left")
    result_label.pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()
