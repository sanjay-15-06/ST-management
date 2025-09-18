import sys
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QListWidget,
    QApplication, QMessageBox
)
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
import requests
from io import BytesIO


# Tourist places data: 10 states with 5 places each (name, image_url, description)
tourist_places_by_state = {
    "Rajasthan": [
        {"name": "Hawa Mahal", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2a/Hawa_Mahal_in_Jaipur_-_Panorama_2.jpg/320px-Hawa_Mahal_in_Jaipur_-_Panorama_2.jpg", "description": "Iconic palace of winds with 953 windows in Jaipur."},
        {"name": "Amber Fort", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c9/Amber_Fort_in_Jaipur.jpg/320px-Amber_Fort_in_Jaipur.jpg", "description": "Majestic fort palace overlooked by Maota Lake."},
        {"name": "Jaisalmer Fort", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/60/Jaisalmer_fort_1.JPG/320px-Jaisalmer_fort_1.JPG", "description": "Golden fort in Thar desert with intricate carvings."},
        {"name": "City Palace Jaipur", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ee/City_Palace_-_Jaipur.JPG/320px-City_Palace_-_Jaipur.JPG", "description": "Royal residence with museums in Jaipur."},
        {"name": "Jantar Mantar", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ec/Jantar_Mantar%2C_Jaipur_-_India_-_Diliff.jpg/320px-Jantar_Mantar%2C_Jaipur_-_India_-_Diliff.jpg", "description": "Large collection of architectural astronomical instruments."}
    ],
    "Kerala": [
        {"name": "Munnar", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6a/Tea_Estate_in_Munnar_Kerala_India_2017_06_24_02.JPG/320px-Tea_Estate_in_Munnar_Kerala_India_2017_06_24_02.JPG", "description": "Famous hill station known for tea plantations."},
        {"name": "Alleppey Backwaters", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7a/Alleppey_Kerala_boat_house.jpg/320px-Alleppey_Kerala_boat_house.jpg", "description": "Scenic network of canals with houseboats."},
        {"name": "Fort Kochi", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/bc/Fort_Kochi_seaside_church.jpg/320px-Fort_Kochi_seaside_church.jpg", "description": "Historic colonial town with Chinese fishing nets."},
        {"name": "Athirappilly Falls", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cf/Athirappilly_falls.jpg/320px-Athirappilly_falls.jpg", "description": "Largest waterfall in Kerala."},
        {"name": "Varkala Beach", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/fb/Varkala_Cliffs_and_Beach_%2826826886311%29.jpg/320px-Varkala_Cliffs_and_Beach_%2826826886311%29.jpg", "description": "Beautiful beach with cliffs and cliffs-top temples."}
    ],
    "Maharashtra": [
        {"name": "Gateway of India", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e3/Gateway_of_India_Mumbai_03-2016_img3.jpg/320px-Gateway_of_India_Mumbai_03-2016_img3.jpg", "description": "Iconic colonial-era waterfront monument in Mumbai."},
        {"name": "Ajanta Caves", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/62/Ajanta_Caves_1.jpg/320px-Ajanta_Caves_1.jpg", "description": "Ancient Buddhist rock-cut caves with murals."},
        {"name": "Elephanta Caves", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2c/Elephanta_Caves_-_Stupa_3m.jpg/320px-Elephanta_Caves_-_Stupa_3m.jpg", "description": "UNESCO World Heritage site with rock-cut temples."},
        {"name": "Sanjay Gandhi National Park", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3a/Sanjay_Gandhi_National_Park_Backdrop.jpg/320px-Sanjay_Gandhi_National_Park_Backdrop.jpg", "description": "Large protected forest area in Mumbai."},
        {"name": "Shirdi", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e7/Shirdi_Sai_Baba_Temple.jpg/320px-Shirdi_Sai_Baba_Temple.jpg", "description": "Famous pilgrimage town, home of Sai Baba shrine."}
    ],
    "Tamil Nadu": [
        {"name": "Meenakshi Temple", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/51/Meenakshi_Temple%2C_Madurai.JPG/320px-Meenakshi_Temple%2C_Madurai.JPG", "description": "Historic temple with intricate carvings in Madurai."},
        {"name": "Ooty", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/87/Ooty_lake_over_view.JPG/320px-Ooty_lake_over_view.JPG", "description": "Popular hill station with botanical gardens and lake."},
        {"name": "Mahabalipuram", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/70/Mahabalipuram_shore_temple.jpg/320px-Mahabalipuram_shore_temple.jpg", "description": "UNESCO site famous for shore temple and rock architecture."},
        {"name": "Kanyakumari", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9d/Kanyakumari_Sunset.jpg/320px-Kanyakumari_Sunset.jpg", "description": "Southernmost tip of India with confluence of 3 seas."},
        {"name": "Coimbatore", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/02/Marudamalai_Temple.jpg/320px-Marudamalai_Temple.jpg", "description": "Industrial city with nearby temples and hill stations."}
    ],
    "Karnataka": [
        {"name": "Hampi", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/86/Vittala_Temple_Hampi.jpg/320px-Vittala_Temple_Hampi.jpg", "description": "UNESCO site with ruins of Vijayanagara Empire."},
        {"name": "Mysore Palace", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Mysore_Palace_Illuminated_Diwali.jpg/320px-Mysore_Palace_Illuminated_Diwali.jpg", "description": "Royal heritage palace beautifully lit at night."},
        {"name": "Coorg", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/96/Coorg_countryside.jpg/320px-Coorg_countryside.jpg", "description": "Coffee-growing hill station with scenic landscapes."},
        {"name": "Gokarna", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/af/Gokarna_Beach.JPG/320px-Gokarna_Beach.JPG", "description": "Beautiful beach town with temples and laid-back vibe."},
        {"name": "Bandipur National Park", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e9/Bandipur_Tiger_Reserve.jpg/320px-Bandipur_Tiger_Reserve.jpg", "description": "Tiger reserve and wildlife sanctuary."}
    ],
    "Uttar Pradesh": [
        {"name": "Taj Mahal", "image_url": "https://upload.wikimedia.org/wikipedia/commons/d/da/Taj-Mahal.jpg", "description": "World famous ivory-white marble mausoleum."},
        {"name": "Varanasi Ghats", "image_url": "https://upload.wikimedia.org/wikipedia/commons/9/9b/Varanasi_Dusk.jpg", "description": "Spiritual city with riverfront ghats on the Ganges."},
        {"name": "Fatehpur Sikri", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cd/Fatehpur_Sikri_01-2016_img3.jpg/320px-Fatehpur_Sikri_01-2016_img3.jpg", "description": "Mughal city founded by emperor Akbar."},
        {"name": "Sarnath", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/33/Dhamek_Stupa_Sarnath_India_2016_01.jpg/320px-Dhamek_Stupa_Sarnath_India_2016_01.jpg", "description": "Buddhist pilgrimage site where Buddha gave first sermon."},
        {"name": "Agra Fort", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Agra_Fort_from_Yamuna_River.jpg/320px-Agra_Fort_from_Yamuna_River.jpg", "description": "Historic Mughal Fort near the Taj Mahal."}
    ],
    "West Bengal": [
        {"name": "Darjeeling", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b3/Darjeeling_Toy_Train_tunnel_side_view.jpg/320px-Darjeeling_Toy_Train_tunnel_side_view.jpg", "description": "Famous hill station known for tea plantations."},
        {"name": "Sundarbans", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/ff/Sundarbans_Delta_2015.jpeg/320px-Sundarbans_Delta_2015.jpeg", "description": "Largest mangrove forest and tiger reserve."},
        {"name": "Victoria Memorial", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9d/Victoria_Memorial%2C_Calcutta_16-11-2012_192.JPG/320px-Victoria_Memorial%2C_Calcutta_16-11-2012_192.JPG", "description": "Grand marble monument in Kolkata."},
        {"name": "Howrah Bridge", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/12/Howrah_Bridge_and_Hoogly_River_from_Kolkata_Eyewitness_Tour.jpg/320px-Howrah_Bridge_and_Hoogly_River_from_Kolkata_Eyewitness_Tour.jpg", "description": "Iconic cantilever bridge in Kolkata."},
        {"name": "Belur Math", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9f/Belur_Math_IMG_4369.jpg/320px-Belur_Math_IMG_4369.jpg", "description": "Headquarters of Ramakrishna Math and Mission."}
    ],
    "Goa": [
        {"name": "Baga Beach", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8f/Goa--Baga_Beach.jpg/320px-Goa--Baga_Beach.jpg", "description": "Popular beach known for nightlife and water sports."},
        {"name": "Basilica of Bom Jesus", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/07/Basilica_of_Bom_Jesus_Shreveport_TX_2013-05-18_001.jpg/320px-Basilica_of_Bom_Jesus_Shreveport_TX_2013-05-18_001.jpg", "description": "UNESCO church with relics of St. Francis Xavier."},
        {"name": "Dudhsagar Falls", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Dudhsagar_waterfall.jpg/320px-Dudhsagar_waterfall.jpg", "description": "Tall waterfall on the Mandovi River."},
        {"name": "Fort Aguada", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/11/Fort_Aguada%2C_Goa%2C_India.JPG/320px-Fort_Aguada%2C_Goa%2C_India.JPG", "description": "17th century Portuguese fort overlooking the Arabian Sea."},
        {"name": "Anjuna Flea Market", "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f0/Anjuna_flea_market_goa.jpg/320px-Anjuna_flea_market_goa.jpg", "description": "Weekend market popular with tourists."}
    ]
}


class TouristPlacesWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tourist Places by State")
        self.setGeometry(300, 300, 700, 500)

        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        self.state_dropdown = QComboBox()
        self.state_dropdown.addItems(sorted(tourist_places_by_state.keys()))
        self.state_dropdown.currentTextChanged.connect(self.on_state_changed)
        main_layout.addWidget(self.state_dropdown)

        h_layout = QHBoxLayout()
        main_layout.addLayout(h_layout)

        self.place_list = QListWidget()
        self.place_list.currentRowChanged.connect(self.show_place_details)
        h_layout.addWidget(self.place_list, 2)

        self.image_label = QLabel()
        self.image_label.setFixedSize(300, 200)
        self.image_label.setAlignment(Qt.AlignCenter)
        h_layout.addWidget(self.image_label, 3)

        self.details_label = QLabel()
        self.details_label.setWordWrap(True)
        h_layout.addWidget(self.details_label, 5)

        self.on_state_changed(self.state_dropdown.currentText())

    def on_state_changed(self, state):
        self.place_list.clear()
        self.places = tourist_places_by_state.get(state, [])
        for place in self.places:
            self.place_list.addItem(place["name"])
        if self.places:
            self.place_list.setCurrentRow(0)
        else:
            self.image_label.clear()
            self.details_label.clear()

    def show_place_details(self, index):
        if index < 0 or index >= len(self.places):
            self.image_label.clear()
            self.details_label.clear()
            return

        place = self.places[index]
        self.details_label.setText(place["description"])

        try:
            import requests
            response = requests.get(place["image_url"])
            image_data = BytesIO(response.content)
            pixmap = QPixmap()
            pixmap.loadFromData(image_data.read())
            pixmap = pixmap.scaled(self.image_label.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.image_label.setPixmap(pixmap)
        except Exception:
            self.image_label.setText("Image not available.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TouristPlacesWidget()
    window.show()
    sys.exit(app.exec_())
