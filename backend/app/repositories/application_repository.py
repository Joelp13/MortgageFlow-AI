from sqlalchemy.orm import Session

from app.models.entities import Application


class ApplicationRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, application: Application):

        print("Repository: adding application")

        try:

            self.db.add(application)

            print("Repository: committing")

            self.db.commit()

            print("Repository: refreshing")

            self.db.refresh(application)

            print("Repository: create successful")

            return application

        except Exception as ex:

            self.db.rollback()

            print("\n========== DATABASE ERROR ==========")
            print(type(ex).__name__)
            print(str(ex))
            print("====================================\n")

            raise

    def get_by_record_id(self, record_id: str):
        return (
            self.db.query(Application)
            .filter(Application.record_id == record_id)
            .order_by(Application.version.desc())
            .first()
        )

    def get_all(self):
        return self.db.query(Application).all()

    def update(self, application: Application):
        self.db.commit()
        self.db.refresh(application)
        return application

    def delete(self, application: Application):
        self.db.delete(application)
        self.db.commit()