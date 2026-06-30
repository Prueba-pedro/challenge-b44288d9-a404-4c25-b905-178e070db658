from app.models.product import Base, engine

Base.metadata.create_all(bind=engine)