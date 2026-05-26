from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

servico = Service(ChromeDriverManager().install())

navegador = webdriver.Chrome(service=servico)

navegador.get('https://www.bible.com/pt/bible/1/GEN.1.NVI')

navegador.find_element('xpath', '//*[@id="__next"]/div[2]/header/div/div[2]/div/input').send_keys('João 3:16')

navegador.find_element ('xpath', '//*[@id="__next"]/div[2]/header/div/div[2]/div/div/button').click() 