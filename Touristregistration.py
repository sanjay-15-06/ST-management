import sys
import sqlite3
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QComboBox,
    QPushButton, QFormLayout, QMessageBox
)
from PyQt5.QtCore import pyqtSignal

DB_NAME = "tourist_safety_system.db"

class TouristRegistration(QWidget):
    # ✅ Signal to notify MainApp
    registration_success = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Tourist Management - Registration")
        self.setGeometry(250, 250, 500, 400)

        self.init_db()

        form_layout = QFormLayout()

        # 1. Indian or Foreign
        self.nationality = QComboBox()
        self.nationality.addItems(["Select", "Indian", "Foreigner"])
        form_layout.addRow("Nationality:", self.nationality)

        # 2. Purpose of visit
        self.purpose = QLineEdit()
        form_layout.addRow("Purpose of Visit:", self.purpose)

        # 3. Contact details
        self.contact = QLineEdit()
        form_layout.addRow("Contact Details:", self.contact)

        # 4. Government ID
        self.gov_id = QLineEdit()
        form_layout.addRow("Govt. ID (Passport/Aadhaar):", self.gov_id)

        # 5. Place of Stay
        self.stay = QLineEdit()
        form_layout.addRow("Place of Stay:", self.stay)

        # 6. Mode of Transport
        self.transport_mode = QComboBox()
        self.transport_mode.addItems(["Select", "Flight", "Train", "Bus", "Car", "Taxi"])
        self.transport_mode.currentTextChanged.connect(self.toggle_vehicle_field)
        form_layout.addRow("Mode of Travel:", self.transport_mode)

        # 7. Vehicle Reg No (only for Car/Taxi)
        self.vehicle_reg = QLineEdit()
        self.vehicle_reg.setPlaceholderText("Enter Vehicle Registration Number")
        self.vehicle_reg.setDisabled(True)
        form_layout.addRow("Vehicle Reg No:", self.vehicle_reg)

        # Submit button
        self.submit_btn = QPushButton("Submit")
        self.submit_btn.clicked.connect(self.submit_form)
        form_layout.addRow(self.submit_btn)

        self.setLayout(form_layout)

    def init_db(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tourists (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nationality TEXT,
                purpose TEXT,
                contact TEXT,
                govt_id TEXT,
                stay TEXT,
                transport_mode TEXT,
                vehicle_reg TEXT
            )
        """)
        conn.commit()
        conn.close()

    def toggle_vehicle_field(self, text):
        if text in ["Car", "Taxi"]:
            self.vehicle_reg.setDisabled(False)
        else:
            self.vehicle_reg.setDisabled(True)
            self.vehicle_reg.clear()

    def submit_form(self):
        data = {
            "Nationality": self.nationality.currentText(),
            "Purpose": self.purpose.text(),
            "Contact": self.contact.text(),
            "Govt ID": self.gov_id.text(),
            "Stay": self.stay.text(),
            "Transport Mode": self.transport_mode.currentText(),
            "Vehicle Reg": self.vehicle_reg.text() if self.transport_mode.currentText() in ["Car", "Taxi"] else "N/A"
        }

        if (data["Nationality"] == "Select" or not data["Purpose"] or
                not data["Contact"] or not data["Govt ID"] or data["Transport Mode"] == "Select"):
            QMessageBox.warning(self, "Error", "Please fill all required fields!")
            return

        try:
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO tourists (nationality, purpose, contact, govt_id, stay, transport_mode, vehicle_reg)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (data["Nationality"], data["Purpose"], data["Contact"], data["Govt ID"],
                  data["Stay"], data["Transport Mode"], data["Vehicle Reg"]))
            conn.commit()
            conn.close()

            QMessageBox.information(self, "Success", "Tourist Registered Successfully!")

            # ✅ Emit signal to MainApp
            self.registration_success.emit()

            self.reset_form()

        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Error saving data: {str(e)}")

    def reset_form(self):
        self.nationality.setCurrentIndex(0)
        self.purpose.clear()
        self.contact.clear()
        self.gov_id.clear()
        self.stay.clear()
        self.transport_mode.setCurrentIndex(0)
        self.vehicle_reg.clear()
        self.vehicle_reg.setDisabled(True)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TouristRegistration()
    window.show()
    sys.exit(app.exec_())
