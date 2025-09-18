from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QListWidget, QMessageBox
from PyQt5.QtCore import pyqtSignal, QTimer
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QMessageBox, QHBoxLayout

class SOSWindow(QWidget):
    sos_triggered = pyqtSignal(str, float, float)  # Signal to notify Admin with user and location

    def __init__(self, tourist_name, emergency_contact):
        super().__init__()
        self.setWindowTitle("SOS Alert")
        self.tourist_name = tourist_name
        self.emergency_contact = emergency_contact

        layout = QVBoxLayout()
        layout.addWidget(QLabel(f"SOS triggered by: {self.tourist_name}"))
        self.cancel_btn = QPushButton("Cancel SOS")
        self.cancel_btn.clicked.connect(self.cancel_sos)
        layout.addWidget(self.cancel_btn)
        self.setLayout(layout)

        # Start sending SOS alerts on timer (simulate location updates)
        self.latitude = 28.6139    # Example initial location (Delhi)
        self.longitude = 77.2090
        self.timer = QTimer()
        self.timer.timeout.connect(self.send_sos_update)
        self.timer.start(10000)  # every 10 seconds

        self.send_initial_alert()

    def send_initial_alert(self):
        # Send SMS to emergency contact using API (mocked here)
        QMessageBox.information(self, "SOS Alert", f"Notified emergency contact {self.emergency_contact} for {self.tourist_name}.")
        self.sos_triggered.emit(self.tourist_name, self.latitude, self.longitude)

    def send_sos_update(self):
        # Update location (simulate movement)
        self.latitude += 0.0001
        self.longitude += 0.0001
        self.sos_triggered.emit(self.tourist_name, self.latitude, self.longitude)

    def cancel_sos(self):
        self.timer.stop()
        QMessageBox.information(self, "SOS Cancelled", "SOS alert cancelled.")
        self.close()

# Admin view for live SOS tracking
class SOSAdminView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Live SOS Tracker - Admin")
        self.resize(600, 400)
        self.sos_data = {}

        layout = QVBoxLayout()
        layout.addWidget(QLabel("<h3>Live SOS Alerts</h3>"))

        self.sos_list = QListWidget()
        layout.addWidget(self.sos_list)

        self.setLayout(layout)

    def update_location(self, tourist_name, lat, lon):
        display_text = f"{tourist_name}: Lat {lat:.5f}, Lon {lon:.5f}"
        # Update or add info for this tourist
        found = False
        for i in range(self.sos_list.count()):
            item = self.sos_list.item(i)
            if item.text().startswith(tourist_name):
                item.setText(display_text)
                found = True
                break
        if not found:
            self.sos_list.addItem(display_text)
