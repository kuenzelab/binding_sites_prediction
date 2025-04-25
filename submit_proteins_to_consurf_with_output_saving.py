'''This script submits protein pdb to Consurf website'''

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from datetime import datetime
import tempfile
import time
import shutil
import os

startTime = datetime.now()

# Define your protein data
proteins = [
    {"name": "6n4b", "pdb_id": "6n4b", "chain": "A"},

]

email_address = "palina.pliushcheuskaya@uni-leipzig.de"

gecko_driver_path = "/usr/local/bin/geckodriver"

firefox_profile = tempfile.mkdtemp()

#service = Service(gecko_driver_path, service_args=["--marionette-port", "2828"])
service = Service(gecko_driver_path)
options = Options()
#options.log.level = "trace"
#options.set_preference("acceptInsecureCerts", True) 
options.set_preference("browser.download.folderList", 2) 
#options.set_preference("browser.download.manager.showWhenStarting", False)
options.set_preference("browser.download.dir", os.path.expanduser("/home/iwe22/Data/ident_bind_sites/db/pdbbind/non_redundant/consurf/")) 
options.set_preference("browser.helperApps.neverAsk.saveToDisk", "application/zip") 
#options.add_argument(f"--profile={firefox_profile}")
#options.add_argument("--headless") # Uncomment it if you do not want visual GUI


driver = webdriver.Firefox(service=service, options=options)

consurf_url = "https://consurf.tau.ac.il/consurf_index.php"

try:
    for index, protein in enumerate(proteins):
        print(f"Opening tab for protein {index + 1}/{len(proteins)}")

        if index > 0:
            driver.execute_script("window.open();")
        driver.switch_to.window(driver.window_handles[index])
        driver.get(consurf_url)

        WebDriverWait(driver, 10).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

        pdb_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "pdb_ID"))
        )
        pdb_input.clear()
        pdb_input.send_keys(protein["pdb_id"])
        
        
        try:
            popup_close_button = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "#popup.active .close"))
            )
            popup_close_button.click()
            print("Popup closed successfully.")
        except Exception:
            print("No popup detected.")

        WebDriverWait(driver, 1200).until(
            lambda d: any(
                option.get_attribute("value") == protein["chain"]
                for option in d.find_elements(By.CSS_SELECTOR, "#PDB_chain option")
            )
        )

        chain_dropdown = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "PDB_chain"))
        )

        try:
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", chain_dropdown)

            chain_selector = Select(chain_dropdown)
            chain_selector.select_by_value(protein["chain"])
        except Exception as chain_error:
            print(f"Retrying chain selection due to error: {chain_error}")

            driver.execute_script(
                "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('change'));",
                chain_dropdown,
                protein["chain"]
            )

        job_name_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "JOB_TITLE"))
        )
        job_name_input.clear()
        job_name_input.send_keys(protein["name"])

        email_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "user_email"))
        )
        email_input.clear()
        email_input.send_keys(email_address)

        submit_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//input[@value='Submit With Default Parameters']"))
        )
        submit_button.click()

    for index, protein in enumerate(proteins):
        driver.switch_to.window(driver.window_handles[index])
        try:
            go_to_results_link = WebDriverWait(driver, 1800).until(
                EC.presence_of_element_located((By.XPATH, "//a[contains(text(), 'Go To The Results')]"))
            )
            go_to_results_link.click()

            download_all_button = WebDriverWait(driver, 120).until(
                EC.presence_of_element_located((By.XPATH, "//a[@id='download_all_btn']"))
            )
            download_all_button.click()

            print(f"Protein {index + 1} results downloaded successfully.")
        except Exception as e:
            print(f"Failed to access results or download for protein {index + 1}: {e}")

finally:
	timeDiff = datetime.now() - startTime
	print(f"Time taken for execution: {timeDiff}")
#os.system('pkill firefox')

