from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# ----------------------------------------
# CONFIGURAÇÃO DO SELENIUM + CHROMEDRIVER
# ----------------------------------------
def iniciar_driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    return webdriver.Chrome(service=service, options=options)


# ----------------------------------------
# FUNÇÃO PRINCIPAL DO BOT
# ----------------------------------------
def jogar_cookie_clicker():
    driver = iniciar_driver()
    driver.get("https://orteil.dashnet.org/cookieclicker/")

    time.sleep(8)  # Aguarda o jogo carregar

    # Fechar pop-up de idioma se existir
    try:
        driver.find_element(By.ID, "langSelect-EN").click()
        time.sleep(3)
    except:
        pass

    # Localiza o cookie principal
    cookie = driver.find_element(By.ID, "bigCookie")

    # Área de upgrades e produtos
    upgrades = driver.find_element(By.ID, "upgrades")
    products = driver.find_element(By.ID, "products")

    actions = ActionChains(driver)

    # Loop principal
    while True:
        try:
            # Clique no cookie
            actions.click(cookie).perform()

            # Comprar upgrades disponíveis
            upgrade_items = upgrades.find_elements(By.CLASS_NAME, "enabled")
            if upgrade_items:
                upgrade_items[0].click()

            # Comprar produtos disponíveis
            product_items = products.find_elements(By.CLASS_NAME, "enabled")
            if product_items:
                product_items[-1].click()

        except Exception:
            pass  # Ignora erros temporários do jogo


# ----------------------------------------
# EXECUTAR O BOT
# ----------------------------------------
if __name__ == "__main__":
    jogar_cookie_clicker()
