import pandas as pd
from playwright.sync_api import sync_playwright

df = pd.read_excel("src/rpa_teste/challenge.xlsx")
df.columns = df.columns.str.strip()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
    page.goto("http://www.rpachallenge.com/")
    page.click("button:has-text('Start')")
    
    for index, data in df.iterrows():
        name = data["First Name"]
        last_name = data["Last Name"]
        company_name = data["Company Name"]
        role = data["Role in Company"]
        adress = data["Address"]
        email = data["Email"]
        phone_num = data["Phone Number"]
        
        page.fill("[ng-reflect-name='labelFirstName']", str(name))
        page.fill("[ng-reflect-name='labelLastName']",str(last_name))
        page.fill("[ng-reflect-name='labelCompanyName']",str(company_name))
        page.fill("[ng-reflect-name='labelRole']",str(role))
        page.fill("[ng-reflect-name='labelAddress']",str(adress))
        page.fill("[ng-reflect-name='labelEmail']",str(email))
        page.fill("[ng-reflect-name='labelPhone']",str(phone_num))
        
        page.click("input[type='submit']")
        
    print("Automação finalizada")
    browser.close()