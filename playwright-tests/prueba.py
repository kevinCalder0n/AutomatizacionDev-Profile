from playwright.sync_api import sync_playwright

def test_localhost():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=False)
        page = browser.new_page()
        page.goto("http://localhost:4200")
        print("Navegador abierto en http://localhost:4200. Realiza las acciones manualmente y cierra el navegador cuando termines.")
        input("Presiona Enter para cerrar el navegador... ")
        browser.close()

if __name__ == "__main__":
    test_localhost()