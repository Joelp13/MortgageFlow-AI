from app.database.db import SessionLocal
from app.services.intake_service import IntakeService


def main():

    db = SessionLocal()

    service = IntakeService(db)

    result = service.process_file("../seed/feed.json")

    print()

    print("Processed:", result.processed_records)

    print()

    for record in result.parser_results[:3]:
        print(record)

    db.close()


if __name__ == "__main__":
    main()