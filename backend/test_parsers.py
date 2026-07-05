from app.services.parsers.parser_factory import ParserFactory


def test_json():

    results = ParserFactory.parse("../seed/feed.json")

    print(f"JSON Records: {len(results)}")

    print(results[0])


def test_pdf():

    results = ParserFactory.parse("../seed/inbox/REC-007_v1.pdf")

    print(results[0])


def test_email():

    results = ParserFactory.parse("../seed/inbox/REC-006_v1.eml")

    print(results[0])


if __name__ == "__main__":

    test_json()

    test_pdf()

    test_email()