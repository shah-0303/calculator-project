# history.py

history = []


def save_history(operation):
    history.append(operation)


def show_history():
    if len(history) == 0:
        print("No history found.")

    else:
        print("\n===== Calculation History =====")

        for item in history:
            print(item)