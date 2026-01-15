from src import create_app
from src.fake_data import UserFactory, SpeciesFactory, HabitatFactory, PenguinFactory, BiodiversityFactory

app = create_app()

with app.app_context():
    user_factory = UserFactory()
    for _ in range(5):
        user = user_factory.insert()
        print(user.serialize())

    species_factory = SpeciesFactory()
    inserted = species_factory.species_gen()
    print(f"Inserted {len(inserted)} penguin species.")
    for s in inserted:
        print(s.serialize())

    habitat_factory = HabitatFactory()
    for _ in range(5):
        habitat_factory.insert()

    penguin_factory = PenguinFactory()
    for _ in range(10):
        penguin_factory.insert()

    biodiversity_factory = BiodiversityFactory()
    for _ in range(10):
        biodiversity_factory.insert()
