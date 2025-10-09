import gspread
from google.oauth2.service_account import Credentials

from config import SERVICE_ACCOUNT_FILE, SHEET_URL

SERVICE_ACCOUNT_FILE = 'account_key.json'

# sheet_url = "https://docs.google.com/spreadsheets/d/1ifNol1ns8TONVJYEnSe9NsUp4vOjuu3P1txoixPbJB4/edit"
sheet_url = SHEET_URL
service_account_path = SERVICE_ACCOUNT_FILE 

def write_to_google_sheet(rows):
    SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
    creds = Credentials.from_service_account_file(service_account_path, scopes=SCOPES)
    client = gspread.authorize(creds)
    sheet = client.open_by_url(sheet_url)
    worksheet = sheet.sheet1 
    for row in rows:
        worksheet.append_row(row)

    return len(rows)