from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QTextEdit, QComboBox, QPushButton, QListWidget, QMessageBox
from database import save_feedback, get_all_feedback
from PyQt5.QtGui import QPainter, QPixmap


class FeedbackWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tourist Feedback")
        self.setGeometry(400, 400, 400, 400)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Your Name:"))
        self.name_input = QLineEdit()
        layout.addWidget(self.name_input)

        layout.addWidget(QLabel("Your Feedback:"))
        self.feedback_text = QTextEdit()
        layout.addWidget(self.feedback_text)

        layout.addWidget(QLabel("Rate your experience:"))
        self.rating = QComboBox()
        self.rating.addItems(["1", "2", "3", "4", "5"])
        layout.addWidget(self.rating)

        self.submit_btn = QPushButton("Submit Feedback")
        self.submit_btn.clicked.connect(self.submit_feedback)
        layout.addWidget(self.submit_btn)

        layout.addWidget(QLabel("Recent Feedbacks:"))
        self.feedback_list = QListWidget()
        layout.addWidget(self.feedback_list)
        self.load_feedbacks()

        self.setLayout(layout)

    def submit_feedback(self):
        name = self.name_input.text().strip()
        feedback = self.feedback_text.toPlainText().strip()
        rating = int(self.rating.currentText())

        if not name or not feedback:
            QMessageBox.warning(self, "Input Error", "Please enter your name and feedback.")
            return

        save_feedback(name, feedback, rating)
        QMessageBox.information(self, "Thank you", "Your feedback has been submitted.")
        self.name_input.clear()
        self.feedback_text.clear()
        self.rating.setCurrentIndex(0)
        self.load_feedbacks()

    def load_feedbacks(self):
        self.feedback_list.clear()
        feedbacks = get_all_feedback()
        for fb in reversed(feedbacks[-10:]):
            self.feedback_list.addItem(f"{fb[0]} (Rating: {fb[2]}): {fb[1]}")
