# Define a base class Feedbacker with a method to provide positive and one for negative feedback
# Derive a PrintFeedbacker and a TkinterFeedbacker as a form of polymorphism
class Feedbacker:
    def provide_positive_feedback(self, message):
        raise NotImplementedError("Subclasses should implement this method.")

    def provide_negative_feedback(self, message):
        raise NotImplementedError("Subclasses should implement this method.")

class PrintFeedbacker(Feedbacker):
    def provide_positive_feedback(self, message):
        # Implementation for providing positive feedback using the print function
        print(f"Print Positive Feedback: {message}")

    def provide_negative_feedback(self, message):
        # Implementation for providing negative feedback using the print function
        print(f"Print Negative Feedback: {message}")

from tkinter import messagebox, Tk

class TkinterFeedbacker(Feedbacker):
    def __init__(self):
        # Initialize a hidden Tkinter root window
        self.root = Tk()
        self.root.withdraw()  # Hide the main window

    def provide_positive_feedback(self, message):
        # Implementation for providing positive feedback using a Tkinter message box
        messagebox.showinfo("Positive Feedback", message)

    def provide_negative_feedback(self, message):
        # Implementation for providing negative feedback using a Tkinter message box
        messagebox.showerror("Negative Feedback", message)


if __name__ == "__main__":
    # Example usage of the Feedbacker classes
    feedbacker = PrintFeedbacker()
    feedbacker.provide_positive_feedback("Great job!")
    feedbacker.provide_negative_feedback("Needs improvement.")

    feedbacker = TkinterFeedbacker()
    feedbacker.provide_positive_feedback("Well done!")
    feedbacker.provide_negative_feedback("Please try again.")