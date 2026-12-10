import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name('H:/INGREDIENTS/gs-for-ingredients-71c858a7c43c.json', scope)
gc = gspread.authorize(creds)
spreadsheet_key = '<REDACTED-old-2023-sheet-id>'

worksheet = gc.open_by_key(spreadsheet_key).sheet1
data = worksheet.get_all_values()
df = pd.DataFrame(data[1:], columns=data[0])
meals = df['recipe_name'].unique().tolist()

print(meals)