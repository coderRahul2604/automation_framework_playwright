from playwright.sync_api import Page, TimeoutError
import logging

logging.basicConfig(
    level=logging.INFO,  # Set minimum level to INFO (DEBUG < INFO < WARNING < ERROR < CRITICAL)
    format="%(asctime)s [%(levelname)s] %(message)s",  # Format of log messages
    datefmt="%Y-%m-%d %H:%M:%S"
)

def wait_for_element(page: Page, selector, timeout: int = 5000) -> bool:
    """
    Accepts either a string selector or a Locator object.
    """
    try:
        logging.info(f"[WAIT] Waiting for: {selector}")

        if isinstance(selector, str):
            page.wait_for_selector(selector, timeout=timeout)
        else:  # Locator
            selector.wait_for(timeout=timeout)

        return True

    except TimeoutError:
        logging.exception(f"[ERROR] Element not visible: {selector}")
        return False

    except Exception as e:
        logging.exception(f"[EXCEPTION] Error while waiting for {selector}: {e}")
        return False

def click_element(page: Page, selector, timeout: int = 5000) -> bool:
    """
    Clicks using either a string selector or a Locator.
    """
    try:
        if not wait_for_element(page, selector, timeout):
            logging.error(f"Cannot click, element not visible: {selector}")
            return False

        logging.info(f"Clicking: {selector}")

        # Handle string selectors
        if isinstance(selector, str):
            page.click(selector)
        else:
            # Handle Locator objects
            selector.click()

        return True

    except Exception as e:
        logging.exception(f"[EXCEPTION] Click failed for {selector}: {e}")
        return False

def get_element_text(page: Page, selector, timeout: int = 5000):
    """
    Works with both string selector or Locator object.
    """

    try:
        if not wait_for_element(page, selector, timeout):
            logging.error(f"[ERROR] Cannot get text, element not visible: {selector}")
            return None

        if isinstance(selector, str):
            text = page.inner_text(selector)
        else:
            text = selector.inner_text()

        logging.info(f"[TEXT] Text of {selector}: {text}")

        return text.strip()

    except Exception as e:
        logging.exception(f"[EXCEPTION] Failed to get text for {selector}: {e}")
        return None

def fill_element(page: Page, selector: str, text: str, timeout: int = 5000) -> bool:
    try:
        if wait_for_element(page, selector, timeout):
            logging.info(f"[FILL] Filling {selector} with: {text}")
            page.fill(selector, text)
            return True
        else:
            logging.error(f"[ERROR] Cannot fill, element not visible: {selector}")
            return False
    except Exception as e:
        logging.exception(f"[EXCEPTION] Fill failed for {selector}: {e}")
        return False

def elements_are_visible(page: Page, *selectors: str, timeout: int = 5000) -> bool:
    """
    Returns True only if ALL elements are visible.
    Prints clear info about which ones failed.
    """
    all_ok = True

    for selector in selectors:
        result = wait_for_element(page, selector, timeout)
        if not result:
            logging.error(f"[FAILED] Visibility failed → {selector}")
            all_ok = False
        else:
            get_element_text(page, selector, timeout)

    return all_ok

def read_chart_legend(chart):
    # This locator is now relative to the chart container (perfect!)
    legend_items = chart.locator("ul.oxd-chart-legend li")

    count = legend_items.count()
    print(f"Found {count} legend items in chart")

    result = []

    for i in range(count):
        item = legend_items.nth(i)

        name = item.locator("span.oxd-text--span").inner_text().strip()
        
        color = item.locator("span.oxd-chart-legend-key").evaluate(
            "el => window.getComputedStyle(el).backgroundColor"
        )

        print(f"{i+1}. {name} | {color}")
        result.append({"name": name, "color": color})

    return result

def dismiss_alert(dialog):
    logging.info(f"[ALERT DISMISSED] Message: {dialog.message}")
    dialog.dismiss()

def accept_alert(dialog):
    logging.info(f"[ALERT ACCEPTED] Message: {dialog.message}")
    dialog.accept()
