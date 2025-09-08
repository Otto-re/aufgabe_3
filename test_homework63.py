from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pytest
import time
from selenium.webdriver.support.ui import Select

"""
Starte den Browser $
Navigiere zur URL: http://automationexercise.com $
Überprüfe, ob die Startseite erfolgreich angezeigt wird $
Klicke auf den Button „Signup / Login“ $
Überprüfe, ob „New User Signup!“ sichtbar ist $
Gib Name und E-Mail-Adresse ein $
Klicke auf den Button „Signup“ $
Überprüfe, ob „ENTER ACCOUNT INFORMATION“ sichtbar ist $
Fülle die Angaben aus: Anrede, Name, E-Mail, Passwort, Geburtsdatum $ 
Wähle das Kontrollkästchen „Sign up for our newsletter!“ $
Wähle das Kontrollkästchen „Receive special offers from our partners!“ $
Fülle folgende Angaben aus: Vorname, Nachname, Firma, Adresse, Adresse 2, Land, Bundesland, Stadt, Postleitzahl, Mobilnummer
Klicke auf den Button „Create Account“ $
Überprüfe, ob „ACCOUNT CREATED!“ sichtbar ist §
Klicke auf den Button „Continue“
Überprüfe, ob „Logged in as username“ sichtbar ist
Klicke auf den Button „Delete Account“
Überprüfe, ob „ACCOUNT DELETED!“ sichtbar ist und klicke auf den Button „Continue“
"""

def test_automationexercise():
    driver = webdriver.Chrome()

    driver.get("https://automationexercise.com/")

    wait = WebDriverWait(driver, 10)
    consent_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".fc-button.fc-cta-consent.fc-primary-button")))
    consent_button.click()
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()

    driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-name']").send_keys("maxim peters")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-email']").send_keys("maxim@peters.com")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='signup-button']").click()

    driver.find_element(By.CSS_SELECTOR, "[id='uniform-id_gender1']").click()

    driver.find_element(By.CSS_SELECTOR, "[id='password']").send_keys("Abcde12345.")

    day_dropdown = Select(driver.find_element(By.ID, "days"))
    day_dropdown.select_by_value("7")
    months_dropdown = Select(driver.find_element(By.ID, "months"))
    months_dropdown.select_by_visible_text("May")
    years_dropdown = Select(driver.find_element(By.ID, "years"))
    years_dropdown.select_by_value("1990")

    driver.find_element(By.ID, "newsletter").click()

    driver.find_element(By.ID, "optin").click()

    driver.find_element(By.CSS_SELECTOR, "[data-qa='first_name']").send_keys("Maxim")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='last_name']").send_keys("Peters")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='company']").send_keys("Masterschool")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='address']").send_keys("Brockstreet")

    country_dropdown = Select(driver.find_element(By.ID, "country"))
    country_dropdown.select_by_visible_text("Canada")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='state']").send_keys("NordWest")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='city']").send_keys("Berlin")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='zipcode']").send_keys("33609")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='mobile_number']").send_keys("+49152000666")

    driver.find_element(By.CSS_SELECTOR, "[data-qa='create-account']").click()
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, "[data-qa='continue-button']").click()
    time.sleep(8)
    delete_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/delete_account']")))
    delete_button.click()
    driver.find_element(By.CSS_SELECTOR, "[data-qa='continue-button']").click()
    time.sleep(3)
    driver.quit()
