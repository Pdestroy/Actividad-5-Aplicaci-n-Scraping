from webdriver_manager.chrome import ChromeDriverManager

from selenium import webdriver
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait as Wait
from bs4 import BeautifulSoup
import pandas as pd
import time

USER = "standard_user"

PASSWORD = "secret_sauce"

def main():
    service=Service(ChromeDriverManager().install())
    option=webdriver.ChromeOptions()
    #option.add_argument("--headless")
    option.add_argument("--window-size=1920,1080")
    driver= Chrome(service=service, options=option)
    driver.get("https://www.mercadolibre.com.mx/ofertas/novedades-de-temporada")
    button = driver.find_element(By.CSS_SELECTOR, 'button[data-testid="action:understood-button"]')
    button.click()
    
    #extraccion de datos
    html = driver.page_source
    soup = BeautifulSoup(html, "html.parser")
    titulos = []
    precios = []
    productos = soup.find_all("div", class_="poly-card")
    for producto in productos:

     titulo = producto.find("a", class_="poly-component__title")
     precio = producto.find("span", class_="andes-money-amount")

     if titulo and precio:
        titulos.append(titulo.text.strip())
        precios.append(precio.text.strip())
    
    #dataframe con datos extraidos
    df = pd.DataFrame({
    "titulo": titulos,
    "precio": precios
    })
    print(df)
    
    #de dataframe a archivo .csv
    df.to_csv("productos_mercadolibre.csv", index=False, encoding="utf-8")

    time.sleep(10)
    driver.quit()

if __name__ =="__main__":
    main()