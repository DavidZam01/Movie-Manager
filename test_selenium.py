from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Inicializa Chrome (asegúrate de tener chromedriver)
driver = webdriver.Chrome()

# Abre Google (puedes cambiar por tu proyecto en localhost)
driver.get("https://www.google.com")

# Espera 2 segundos
time.sleep(2)

# Busca la barra de búsqueda por nombre 'q'
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Calidad de Software con Selenium")
search_box.submit()

# Espera 3 segundos para ver resultados
time.sleep(3)

# Cierra navegador
driver.quit()
