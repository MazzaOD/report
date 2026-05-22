import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

load_dotenv()

SMTP_SERVER = "smtp.office365.com"
SMTP_PORT = 587

SENDER_EMAIL = os.getenv("EMAIL_USER")
SENDER_PASSWORD = os.getenv("EMAIL_PASSWORD")

RECIPIENTS = [
    "your_email@company.com"
]


def format_dict(d):
    return "\n".join([f"- {k}: {v}" for k, v in d.items()])

def preview_email(summary, filename):
    def format_dict(d):
        return "".join([f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in d.items()])

    html_content = f"""
    <html>
    <head>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f4f6f8;
                margin: 20px;
            }}

            .container {{
                background-color: white;
                padding: 20px;
                border-radius: 8px;
                box-shadow: 0 2px 6px rgba(0,0,0,0.1);
                max-width: 800px;
                margin: auto;
            }}

            h2 {{
                color: #2F5496;
                border-bottom: 2px solid #ddd;
                padding-bottom: 5px;
            }}

            .metrics {{
                display: flex;
                justify-content: space-between;
                margin: 20px 0;
            }}

            .card {{
                flex: 1;
                margin: 5px;
                padding: 15px;
                border-radius: 6px;
                text-align: center;
                font-size: 14px;
                color: white;
            }}

            .total {{ background-color: #2F5496; }}
            .high {{ background-color: #C00000; }}   /* red */
            .stale {{ background-color: #ED7D31; }}  /* orange */
            .aging {{ background-color: #A5A5A5; }}  /* grey */

            table {{
                width: 100%;
                border-collapse: collapse;
                margin-bottom: 20px;
            }}

            th {{
                background-color: #2F5496;
                color: white;
                text-align: left;
                padding: 8px;
            }}

            td {{
                padding: 8px;
                border-bottom: 1px solid #ddd;
            }}

            tr:hover {{
                background-color: #f1f1f1;
            }}

            .footer {{
                margin-top: 20px;
                font-size: 12px;
                color: #666;
            }}
        </style>
    </head>
    <body>
        <div class="container">

            <h2>Daily Support Report</h2>

            <!-- KEY METRICS -->
            <div class="metrics">
                <div class="card total">
                    <strong>Total Cases</strong><br>
                    {summary['Total Cases']}
                </div>
                <div class="card high">
                    <strong>P1 / P2</strong><br>
                    {summary['High Priority (P1/P2)']}
                </div>
                <div class="card stale">
                    <strong>Stale</strong><br>
                    {summary['Stale Cases (>3 days)']}
                </div>
                <div class="card aging">
                    <strong>Aging</strong><br>
                    {summary['Aging Cases (>7 days)']}
                </div>
            </div>

            <!-- CATEGORY -->
            <h3>Issues by Category</h3>
            <table>
                <tr><th>Category</th><th>Count</th></tr>
                {format_dict(summary['By Category'])}
            </table>

            <!-- PRODUCT -->
            <h3>By Product</h3>
            <table>
                <tr><th>Product</th><th>Count</th></tr>
                {format_dict(summary['By Product'])}
            </table>

            <!-- TEAM -->
            <h3>By Team</h3>
            <table>
                <tr><th>Team</th><th>Count</th></tr>
                {format_dict(summary['By Team'])}
            </table>

            <!-- HIGH PRIORITY -->
            <h3>High Priority Breakdown</h3>
            <table>
                <tr><th>Category</th><th>P1/P2 Count</th></tr>
                {format_dict(summary['High Priority by Category'])}
            </table>

            <div class="footer">
                Generated automatically from support data.  
                Detailed report available in attached CSV.
            </div>

        </div>
    </body>
    </html>
    """

    filename_html = "Daily Report.html"

    with open(filename_html, "w", encoding="utf-8") as f:
        f.write(html_content)

    import webbrowser
    webbrowser.open(filename_html)
def send_report(summary, filename):
    msg = EmailMessage()

    subject = "Daily Support Report"
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = ", ".join(RECIPIENTS)

    body = f"""
Daily Support Summary

Total Cases: {summary['Total Cases']}
High Priority (P1/P2): {summary['High Priority (P1/P2)']}
Stale Cases (>3 days): {summary['Stale Cases (>3 days)']}
Aging Cases (>7 days): {summary['Aging Cases (>7 days)']}

By Category:
{format_dict(summary['By Category'])}

By Product:
{format_dict(summary['By Product'])}

By Team:
{format_dict(summary['By Team'])}

High Priority by Category:
{format_dict(summary['High Priority by Category'])}

See attached report for full details.
"""

    msg.set_content(body)

    # Attach CSV
    with open(filename, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="octet-stream",
            filename=filename
        )

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)

    print("Email sent successfully")