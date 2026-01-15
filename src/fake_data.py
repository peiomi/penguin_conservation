from faker import Faker
from .models import db, User, Penguin, Species, Habitat, Biodiversity
from hashlib import sha512
from secrets import token_hex
from random import choice

def scramble(password: str):
    """Hash and salt the given password"""
    salt = token_hex(16)
    return sha512((password + salt).encode('utf-8')).hexdigest()

class FakeDataFactory:
    def __init__(self):
        self.fake = Faker()

class UserFactory(FakeDataFactory):
    def fake_user(self):
        return User(
            user_name=self.fake.user_name(),
            password=scramble(self.fake.password()),
            first_name=self.fake.first_name(),
            last_name=self.fake.last_name(),
            license_num=self.fake.random_int(min=1000, max=9999),
            employed_at=self.fake.company()
        )

    def insert(self):
        u = self.fake_user()
        db.session.add(u)
        db.session.commit()
        return u

class SpeciesFactory(FakeDataFactory):
    def species_gen(self):
        penguins = {
            "Emperor Penguin": "Aptenodytes forsteri",
            "King Penguin": "Aptenodytes patagonicus",
            "Adélie Penguin": "Pygoscelis adeliae",
            "Chinstrap Penguin": "Pygoscelis antarcticus",
            "Gentoo Penguin": "Pygoscelis papua",
            "Macaroni Penguin": "Eudyptes chrysolophus",
            "Royal Penguin": "Eudyptes schlegeli",
            "Erect-Crested Penguin": "Eudyptes sclateri",
            "Fiordland Penguin": "Eudyptes pachyrhynchus",
            "Snares Penguin": "Eudyptes robustus",
            "Fairy Penguin": "Eudyptula minor",
            "Yellow-Eyed Penguin": "Megadyptes antipodes",
            "Galápagos Penguin": "Spheniscus mendiculus",
            "African Penguin": "Spheniscus demersus",
            "Humboldt Penguin": "Spheniscus humboldti",
            "Magellanic Penguin": "Spheniscus magellanicus",
            "Northern Rockhopper Penguin": "Eudyptes moseleyi",
            "Southern Rockhopper Penguin": "Eudyptes chrysocome"
        }
        inserted_species = []
        for common_name, scientific_name in penguins.items():
            existing = Species.query.filter_by(scientific_name=scientific_name).first()
            if not existing:
                s = Species(
                    scientific_name=scientific_name,
                    common_name=common_name,
                    conservation_status=choice(["Endangered", "Near Threatend", "Least Concern", "Vulnerable", "Critically Endangered" ])
                )
                db.session.add(s)
                inserted_species.append(s)
        db.session.commit()
        return inserted_species


class HabitatFactory(FakeDataFactory):
    def habitat_gen(self):
        habitats = [
            {"country": "Antarctica", "city": "McMurdo Station"},
            {"country": "Argentina", "city": "Ushuaia"},
            {"country": "Chile", "city": "Punta Arenas"},
            {"country": "South Africa", "city": "Cape Town"}
        ]
        habitat_data = self.fake.random_element(habitats)
        return Habitat(
            country=habitat_data["country"],
            city=habitat_data["city"],
            conservatory_name=self.fake.company() if self.fake.boolean() else None
        )

    def insert(self):
        h = self.habitat_gen()
        db.session.add(h)
        db.session.commit()
        return h

class PenguinFactory(FakeDataFactory):
    def fake_penguin(self):
        species = Species.query.all()
        habitats = Habitat.query.all()
        if not species or not habitats:
            raise ValueError("No species or habitats exist, create them first.")
        return Penguin(
            name=self.fake.first_name(),
            date_hatched=self.fake.date_of_birth(minimum_age=0, maximum_age=50),
            sex=choice(['M','F','I']),
            species_id=choice(species).id,
            habitat_id=choice(habitats).id
        )
    
    def insert(self):
        p = self.fake_penguin()
        db.session.add(p)
        db.session.commit()
        return p

class BiodiversityFactory(FakeDataFactory):
    def fake_bio(self):
        species = Species.query.all()
        habitats = Habitat.query.all()
        if not species or not habitats:
            raise ValueError("No species or habitats exist, create them first.")
        return Biodiversity(
            species_id=choice(species).id,
            habitat_id=choice(habitats).id,
            food_sources=self.fake.text(),
            migration_patterns=self.fake.text(),
            climate_change_effects=self.fake.text(),
            human_activity_effects=self.fake.text(),
            breeding=self.fake.text()
        )

    def insert(self):
        b = self.fake_bio()
        db.session.add(b)
        db.session.commit()
        return b




