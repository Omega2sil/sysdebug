import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Discord Injection Test")
    root.geometry("400x180")
    root.resizable(False, False)
    root.configure(bg="#2b2d31")

    title = tk.Label(
        root,
        text="✓ Execution successful!",
        font=("Segoe UI", 17, "bold"),
        fg="#57f287",
        bg="#2b2d31"
    )
    title.pack(pady=(35, 10))

    message = tk.Label(
        root,
        text="discordlib.py has been executed correctly.",
        font=("Segoe UI", 10),
        fg="white",
        bg="#2b2d31"
    )
    message.pack()

    button = tk.Button(
        root,
        text="Close",
        command=root.destroy,
        bg="#5865F2",
        fg="white",
        relief="flat",
        padx=20
    )
    button.pack(pady=20)

    root.mainloop()


if __name__ == "__main__":
    main()
