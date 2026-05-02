import csv
from PyQt6.QtWidgets import QMainWindow, QMessageBox
from view import Ui_MainWindow


class Controller(QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.john_votes = 0
        self.jane_votes = 0

        self.vote_button.clicked.connect(self.vote)
        self.exit_button.clicked.connect(self.show_results)

    def vote(self):


        if self.john_radio.isChecked():
            self.john_votes += 1
            self.result_label.setText("Voted John")

        elif self.jane_radio.isChecked():
            self.jane_votes += 1
            self.result_label.setText("Voted Jane")

        else:
            QMessageBox.warning(self, "Error", "Select a candidate")

    def show_results(self):


        total = self.john_votes + self.jane_votes

        self.result_label.setText(
            f"John - {self.john_votes}, Jane - {self.jane_votes}, Total - {total}"
        )

        self.save_votes()

    def save_votes(self):


        file = open("votes.csv", "w", newline="")
        writer = csv.writer(file)

        writer.writerow(["name", "votes"])
        writer.writerow(["John", self.john_votes])
        writer.writerow(["Jane", self.jane_votes])

        file.close()