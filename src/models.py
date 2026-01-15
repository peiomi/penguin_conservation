from flask_sqlalchemy import SQLAlchemy
import datetime

db = SQLAlchemy()

class Species(db.Model):
    __tablename__ = 'species'
    id = db.Column(db.Integer, primary_key=True)
    scientific_name = db.Column(db.String(128), nullable=False, unique=True)
    common_name = db.Column(db.String(128), nullable=False)
    conservation_status = db.Column(db.Text, nullable=False)



    def __init__(self, scientific_name: str, common_name: str, conservation_status: str):
        self.scientific_name = scientific_name
        self.common_name = common_name
        self.conservation_status = conservation_status

    def serialize(self):
        return {
            'id': self.id,
            'scientific_name': self.scientific_name,
            'common_name': self.common_name,
            'conservation_status': self.conservation_status 
        }

db.Index('idx_species_scientific_common', Species.scientific_name, Species.common_name)

class Penguin(db.Model):
    __tablename__ = 'penguins'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(128))
    date_hatched = db.Column(db.Date)
    sex = db.Column(db.CHAR(1), nullable=False)
    species_id = db.Column(db.Integer, db.ForeignKey('species.id', ondelete='CASCADE'), nullable=False, index=True)
    habitat_id = db.Column(db.Integer, db.ForeignKey('habitats.id', ondelete='CASCADE'), nullable=False, index=True)

    species = db.relationship('Species', backref='penguins')
    habitat = db.relationship('Habitat', backref='penguins')

    def __init__(self, name: str, sex: str, species_id: int, habitat_id: int, date_hatched):
        self.name = name
        self.sex = sex
        self.species_id = species_id
        self.habitat_id = habitat_id
        self.date_hatched = date_hatched

    def serialize(self):
        return {
            'id': self.id,
            'name': self.name,
            'date_hatched': self.date_hatched,
            'sex': self.sex,
            'species_id': self.species_id,
            'habitat_id': self.habitat_id
        }

class Habitat(db.Model):
    __tablename__ = 'habitats'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    country = db.Column(db.String(128), nullable=False)
    city = db.Column(db.String(128), nullable=False)
    conservatory_name = db.Column(db.String(128))

    def __init__(self, country: str, city: str, conservatory_name: str):
        self.country = country
        self.city = city
        self.conservatory_name = conservatory_name

    def serialize(self):
        return{
            'id': self.id,
            'country': self.country,
            'city': self.city,
            'conservatory_name': self.conservatory_name
        }

class Biodiversity(db.Model):
    __tablename__ = 'biodiversity'
    species_id = db.Column(db.Integer, db.ForeignKey('species.id'), primary_key=True)
    habitat_id = db.Column(db.Integer, db.ForeignKey('habitats.id', ondelete='CASCADE'), nullable=False, index=True)
    food_sources = db.Column(db.Text, nullable=False)
    migration_patterns = db.Column(db.Text, nullable=False)
    climate_change_effects = db.Column(db.Text, nullable=False)
    human_activity_effects = db.Column(db.Text, nullable=False)
    breeding = db.Column(db.Text, nullable=False)

    habitat = db.relationship('Habitat', backref='biodiversity')
    species = db.relationship('Species', backref='biodiversity')

    def __init__(self, species_id: int, habitat_id: int, food_sources: str, migration_patterns: str, climate_change_effects: str, human_activity_effects: str, breeding: str):
        self.species_id = species_id
        self.habitat_id = habitat_id
        self.food_sources = food_sources
        self.migration_patterns = migration_patterns
        self.climate_change_effects = climate_change_effects
        self.human_activity_effects = human_activity_effects
        self.breeding = breeding

    def serialize(self):
        return {
            'species_id': self.species_id,
            'habitat_id': self.habitat_id,
            'food_sources': self.food_sources,
            'migration_patterns': self.migration_patterns,
            'climate_change_effects': self.climate_change_effects,
            'human_activity_effects': self.human_activity_effects,
            'breeding': self.breeding
        }

class User(db.Model):
    __tablename__ = 'researchers'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_name = db.Column(db.String(128), unique=True, nullable=False)
    password = db.Column(db.Text, nullable=False)
    first_name = db.Column(db.String(128), nullable=False)
    last_name = db.Column(db.String(128), nullable=False)
    license_num = db.Column(db.Integer, nullable=False)
    employed_at = db.Column(db.String(128))

    posts = db.relationship('Post', backref='user', cascade="all,delete")

    def __init__(self, user_name: str, password: str, first_name: str, last_name: str, license_num: int, employed_at: str):
        self.user_name = user_name
        self.password = password
        self.first_name = first_name
        self.last_name = last_name 
        self.license_num = license_num
        self.employed_at = employed_at

    def serialize(self):
        return {
            'id': self.id,
            'user_name': self.user_name,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'license_num': self.license_num,
            'employed_at': self.employed_at
        }

class Post(db.Model):
    __tablename__ = 'posts'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    content = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('researchers.id'), nullable=False)
    created_at = db.Column(
        db.DateTime,
        default=datetime.datetime.utcnow,
        nullable=False
    )

    def __init__(self, content: str, user_id: int):
        self.content = content
        self.user_id = user_id

    def serialize(self):
        return {
            'id': self.id,
            'content': self.content,
            'created_at': self.created_at.isoformat(),
            'user_id': self.user_id
        }