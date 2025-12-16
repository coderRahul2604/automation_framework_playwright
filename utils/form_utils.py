import re
import logging
from playwright.sync_api import Page, TimeoutError

def fill_form_by_role(page: Page, actions: list, timeout: int = 5000):
    """
    Perform a series of form actions safely in strict-mode.

    Args:
        page: Playwright page object
        actions: List of dictionaries with keys:
                 - type: 'fill', 'click', 'select'
                 - locator: dict with 'role', 'name', 'nth', 'text', 'css', 'filter_text'
                 - value: text to fill or option to select
        timeout: wait timeout for each element
    """
    
    def safe_locator(element, nth=None):
        """Return nth element or first element to avoid strict mode violations."""
        if nth is not None:
            return element.nth(nth)
        return element.first

    for action in actions:
        act_type = action.get("type")
        locator_info = action.get("locator")
        value = action.get("value", None)

        element = None

        # Determine locator type
        if "role" in locator_info:
            element = page.get_by_role(
                role=locator_info["role"], 
                name=locator_info.get("name")
            )
        elif "text" in locator_info:
            element = page.get_by_text(locator_info["text"])
        elif "css" in locator_info:
            element = page.locator(locator_info["css"])
            if "filter_text" in locator_info:
                element = element.filter(has_text=re.compile(locator_info["filter_text"]))

        if element is None:
            logging.warning(f"[WARN] Locator not found for action: {action}")
            continue

        # Apply nth or first to avoid strict mode issues
        target = safe_locator(element, locator_info.get("nth"))

        # Wait for the element
        try:
            target.wait_for(timeout=timeout)
        except TimeoutError:
            logging.error(f"[TIMEOUT] Element not visible: {locator_info}")
            continue
        except Exception as e:
            logging.exception(f"[ERROR] Waiting failed for {locator_info}: {e}")
            continue

        # Perform action safely
        try:
            if act_type == "click":
                target.click()
                logging.info(f"[CLICK] Clicked element: {locator_info}")
            elif act_type == "fill":
                if value is None:
                    logging.warning(f"[WARN] No value provided for fill: {locator_info}")
                    continue
                target.fill(value)
                logging.info(f"[FILL] Filled element {locator_info} with '{value}'")
            elif act_type == "select":
                if value is None:
                    logging.warning(f"[WARN] No value provided for select: {locator_info}")
                    continue
                target.select_option(value)
                logging.info(f"[SELECT] Selected option '{value}' in element {locator_info}")
            else:
                logging.warning(f"[WARN] Unknown action type: {act_type}")
        except Exception as e:
            logging.exception(f"[ERROR] Action {act_type} failed for {locator_info}: {e}")
