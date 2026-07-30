# 📋 Task Specification: Steam Wishlist Price Tracker (spec.md)

## 1. Overview & Objective
Transform an unstructured HTML page from Steam into a clean JSON output containing only currently discounted games. The objective is to build an isolated parser function that processes raw web pages and filters deals accurately without network dependencies inside the parser.

---

## 2. Input Specification
* **Format:** Raw HTML content (String).
* **Source:** Steam Wishlist public profile endpoints.
* **Expected Elements:** HTML nodes containing game app IDs, titles, original prices, discount percentages, and final prices.

---

## 3. Output Specification
* **Format:** Valid JSON Array of Objects.
* **Schema:**
  [
    {
      "app_id": "1086940",
      "title": "Baldur's Gate 3",
      "discount_percent": 20,
      "original_price": "299.00 SAR",
      "discounted_price": "239.20 SAR"
    }
  ]
* **Failure State:** Return an empty JSON list [] if no valid discounts are parsed or if HTML structure is missing required nodes.

---

## 4. Constraints & Requirements
* **No Network Calls:** The parser module must **only** accept HTML strings as input and perform zero HTTP requests.
* **Error Resilience:** Must handle missing price tags gracefully without throwing unhandled AttributeError or IndexError.
* **Zero External Parsing Heavyweights:** Use built-in standard libraries (re, json) or lightweight tools (BeautifulSoup4 / selectolax).
* **Format Consistency:** Currency strings must be normalized (stripped of extra whitespace and trailing characters).

---

## 5. Acceptance Criteria
1. Passing a valid HTML snippet with discounted games yields a strictly typed JSON list matching the schema.
2. Passing an HTML snippet with games that have 0% discount excludes them from the returned output.
3. Invalid or corrupted HTML strings do not crash the script and return [].