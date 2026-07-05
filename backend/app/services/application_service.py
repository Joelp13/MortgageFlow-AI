from app.models.entities import Application
from app.models.contracts import RawWorkRequest
from app.repositories.application_repository import ApplicationRepository


class ApplicationService:

    def __init__(self, db):
        self.repository = ApplicationRepository(db)

    # ---------------------------------------------------------
    # Create
    # ---------------------------------------------------------

    def create_application(
        self,
        request: RawWorkRequest,
    ):

        application = Application(
            record_id=request.record_id,
            owner=request.owner,
            deadline=request.deadline,
            category=request.category,
            amount=request.amount,
            notes=request.notes,
            version=request.version,
            source_type=request.source_type.value,
            normalized=False,
            status="RECEIVED",
        )

        return self.repository.create(application)

    # ---------------------------------------------------------
    # Create Or Version
    # ---------------------------------------------------------

    def create_or_version_application(
        self,
        request: RawWorkRequest,
    ):

        print("\n===== CREATE OR VERSION =====")
        print("Record ID:", request.record_id)

        existing = self.repository.get_by_record_id(
            request.record_id
        )

        print("Existing Application:", existing)

        if existing:

            print("Existing Version:", existing.version)

            version = existing.version + 1

        else:

            print("No existing application found.")

            version = 1

        print("New Version:", version)

        application = Application(

            record_id=request.record_id,

            owner=request.owner,

            deadline=request.deadline,

            category=request.category,

            amount=request.amount,

            notes=request.notes,

            version=version,

            source_type=request.source_type.value,

            normalized=False,

            status="INGESTED",

        )

        print("Creating application...")

        created = self.repository.create(application)

        print("Application created successfully.")

        return created

    # ---------------------------------------------------------
    # Read
    # ---------------------------------------------------------

    def get_application(
        self,
        record_id: str,
    ):

        return self.repository.get_by_record_id(record_id)

    def get_all_applications(self):

        return self.repository.get_all()

    # ---------------------------------------------------------
    # Update
    # ---------------------------------------------------------

    def update_status(
        self,
        record_id: str,
        status: str,
    ):

        application = self.repository.get_by_record_id(record_id)

        if application is None:
            raise ValueError(
                f"Application '{record_id}' not found."
            )

        application.status = status

        return self.repository.update(application)

    def update_normalized(
        self,
        record_id: str,
        normalized: bool,
    ):

        application = self.repository.get_by_record_id(record_id)

        if application is None:
            raise ValueError(
                f"Application '{record_id}' not found."
            )

        application.normalized = normalized

        return self.repository.update(application)

    # ---------------------------------------------------------
    # Delete
    # ---------------------------------------------------------

    def delete_application(
        self,
        record_id: str,
    ):

        application = self.repository.get_by_record_id(record_id)

        if application is None:
            raise ValueError(
                f"Application '{record_id}' not found."
            )

        self.repository.delete(application)