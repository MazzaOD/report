from salesforce_client import fetch_cases
from report_builder import enrich_data, generate_summary, save_report
from send_email import send_report, preview_email


def main():
    print("Fetching case data...")
    
    # No dates needed for test mode
    df = fetch_cases()

    print("Processing data...")
    df = enrich_data(df)

    print("Generating summary...")
    summary = generate_summary(df)

    print("Saving report...")
    filename = save_report(df)

    print("Sending email...")
    ##send_report(summary, filename)
    preview_email(summary, filename)

    print("Done.")


if __name__ == "__main__":
    main()
