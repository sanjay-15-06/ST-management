import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton

# Import your LoginWindow class from login.py
from login import LoginWindow
from feedback import FeedbackWindow
from recommendation import TouristPlacesWidget
from PyQt5.QtGui import QPainter, QPixmap

class MainApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Tourist Management - Dashboard")
        self.setGeometry(200, 200, 800, 500)
        self.background = QPixmap("background.jpg")

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.drawPixmap(self.rect(), self.background)  # fills whole window


        layout = QVBoxLayout()

        # Add labels and buttons
        layout.addWidget(QLabel("<h2 style='color: white;'>Welcome to Smart Tourist Management</h2>"))
        layout.addWidget(QLabel("<p style='color: white;'>Indian tourism is a vital service industry offering rich cultural, spiritual and natural experiences</p>"))
        layout.addWidget(QLabel("<h2 style='color: yellow;'>India is a place where color is double bright!!!!</h2>"))

        # Buttons
        self.register_btn = QPushButton("➕ Register Tourist")
        self.register_btn.clicked.connect(self.open_login_window)
        layout.addWidget(self.register_btn)

        self.recommend_btn = QPushButton("🔮 AI Tourist Recommendations")
        self.recommend_btn.clicked.connect(self.open_recommendation_window)
        layout.addWidget(self.recommend_btn)

        self.feedback_btn = QPushButton("✉️ Tourist Feedback")
        self.feedback_btn.clicked.connect(self.open_feedback_window)
        layout.addWidget(self.feedback_btn)

        self.exit_btn = QPushButton("❌ Logout / Exit")
        self.exit_btn.clicked.connect(self.close)
        layout.addWidget(self.exit_btn)

        self.setLayout(layout)

    def open_login_window(self):
        self.login_window = LoginWindow()
        self.login_window.show()

    def open_feedback_window(self):
        self.feedbacks_window = FeedbackWindow() 
        self.feedbacks_window.show()

    def open_recommendation_window(self):
        self.recommendation_window = TouristPlacesWidget()
        self.recommendation_window.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec_())
