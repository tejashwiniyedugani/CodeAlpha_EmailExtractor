import re
from datetime import datetime

INPUT_FILE = "input.txt"
OUTPUT_FILE = "output_emails.txt"
REPORT_FILE = "report.txt"
LOG_FILE = "logs/extraction_log.txt"


def extract_emails(text):

    pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    emails = re.findall(pattern, text)

    return list(set(emails))


def save_emails(emails):

    with open(OUTPUT_FILE, "w") as file:

        for email in sorted(emails):

            file.write(email + "\n")


def generate_report(emails):

    with open(REPORT_FILE, "w") as report:

        report.write("EMAIL EXTRACTION REPORT\n")
        report.write("=" * 30 + "\n")

        report.write(
            f"Total Unique Emails: {len(emails)}\n\n"
        )

        for email in sorted(emails):

            report.write(email + "\n")


def create_log(emails):

    with open(LOG_FILE, "a") as log:

        log.write(
            f"{datetime.now()} : "
            f"{len(emails)} emails extracted\n"
        )


def main():

    try:

        with open(INPUT_FILE, "r") as file:

            content = file.read()

        emails = extract_emails(content)

        save_emails(emails)

        generate_report(emails)

        create_log(emails)

        print("=" * 40)
        print("EMAIL EXTRACTION SUCCESSFUL")
        print("=" * 40)

        print(
            f"Unique Emails Found: {len(emails)}"
        )

        print(
            f"Saved to: {OUTPUT_FILE}"
        )

        print(
            f"Report Generated: {REPORT_FILE}"
        )

    except FileNotFoundError:

        print("input.txt not found!")


if __name__ == "__main__":

    main()