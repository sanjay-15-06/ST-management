import sys
import sqlite3
import folium
import io
from PyQt5 import QtWidgets, QtWebEngineWidgets
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QComboBox,
    QPushButton, QFormLayout, QMessageBox
)
from PyQt5.QtCore import Qt, pyqtSignal


# -------- Database Helpers --------
DB_NAME = "tourist_safety_system.db"
def init_db():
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
    # You can create geofences and alerts tables similarly if needed
    conn.commit()
    conn.close()

def get_all_tourists():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tourists")
    data = cursor.fetchall()
    conn.close()
    return data

def get_all_geofences():
    # Dummy empty list, implement DB or hardcoded data as needed
    return []

def get_all_alerts():
    # Dummy empty list
    return []

# -------- Tourist Registration --------
class TouristRegistration(QWidget):
    registration_success = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Tourist Management - Registration")
        self.setGeometry(250, 250, 500, 400)

        self.init_db()

        form_layout = QFormLayout()

        self.nationality = QComboBox()
        self.nationality.addItems(["Select", "Indian", "Foreigner"])
        form_layout.addRow("Nationality:", self.nationality)

        self.purpose = QLineEdit()
        form_layout.addRow("Purpose of Visit:", self.purpose)

        self.contact = QLineEdit()
        form_layout.addRow("Contact Details:", self.contact)

        self.gov_id = QLineEdit()
        form_layout.addRow("Govt. ID (Passport/Aadhaar):", self.gov_id)

        self.stay = QLineEdit()
        form_layout.addRow("Place of Stay:", self.stay)

        self.transport_mode = QComboBox()
        self.transport_mode.addItems(["Select", "Flight", "Train", "Bus", "Car", "Taxi"])
        self.transport_mode.currentTextChanged.connect(self.toggle_vehicle_field)
        form_layout.addRow("Mode of Travel:", self.transport_mode)

        self.vehicle_reg = QLineEdit()
        self.vehicle_reg.setPlaceholderText("Enter Vehicle Registration Number")
        self.vehicle_reg.setDisabled(True)
        form_layout.addRow("Vehicle Reg No:", self.vehicle_reg)

        self.submit_btn = QPushButton("Submit")
        self.submit_btn.clicked.connect(self.submit_form)
        form_layout.addRow(self.submit_btn)

        self.setLayout(form_layout)

    def init_db(self):
        init_db()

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

# -------- Admin Dashboard --------
class DashboardApp(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tourist Safety Dashboard")
        self.setGeometry(100, 100, 1200, 800)
        self.layout = QtWidgets.QVBoxLayout(self)

        # Map view
        self.webview = QtWebEngineWidgets.QWebEngineView()
        self.layout.addWidget(self.webview)

        # Refresh button
        self.refresh_btn = QtWidgets.QPushButton("Refresh Map")
        self.refresh_btn.clicked.connect(self.update_map)
        self.layout.addWidget(self.refresh_btn)

        self.update_map()

    def update_map(self):
        base_map = folium.Map(location=[20.5937, 78.9629], zoom_start=5)

        # Geofences
        for gf in get_all_geofences():
            folium.Circle(location=[gf[2], gf[3]], radius=gf[4], color='red', fill=True, fill_opacity=0.2,
                          popup=f"{gf[1]} ({gf[5]})").add_to(base_map)

        # Tourists
        for t in get_all_tourists():
            folium.Marker([t[5] or 20, t[6] or 78], popup=f"{t[1]} ({t[2]})",
                          icon=folium.Icon(color='blue')).add_to(base_map)

        # Alerts
        for a in get_all_alerts():
            folium.Marker([a[4], a[5]], popup=f"{a[2]}: {a[3]}", icon=folium.Icon(color='red')).add_to(base_map)

        data = io.BytesIO()
        base_map.save(data, close_file=False)
        self.webview.setHtml(data.getvalue().decode())

# ------- Login Window -------
class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.setGeometry(400, 400, 350, 200)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Select Login Role:"))
        self.role_combo = QComboBox()
        self.role_combo.addItems(["User", "Admin"])
        layout.addWidget(self.role_combo)

        self.username_edit = QLineEdit()
        self.username_edit.setPlaceholderText("Username")
        layout.addWidget(self.username_edit)

        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText("Password")
        self.password_edit.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password_edit)

        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.login)
        layout.addWidget(self.login_btn)

        self.setLayout(layout)

    def login(self):
        role = self.role_combo.currentText()
        username = self.username_edit.text().strip()
        password = self.password_edit.text().strip()

        # Replace with real auth logic or database check
        if role == "Admin":
            if username == "admin" and password == "admin123":
                QMessageBox.information(self, "Success", "Admin login successful!")
                self.open_admin_dashboard()
            else:
                QMessageBox.warning(self, "Error", "Invalid admin credentials.")
        else:
            if username == "user" and password == "user123":
                QMessageBox.information(self, "Success", "User login successful!")
                self.open_tourist_registration()
            else:
                QMessageBox.warning(self, "Error", "Invalid user credentials.")

    def open_admin_dashboard(self):
        self.dashboard = DashboardApp()
        self.dashboard.show()
        self.close()

    def open_tourist_registration(self):
        self.registration = TouristRegistration()
        self.registration.show()
        self.close()

# -------- Main --------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()
    sys.exit(app.exec_())
