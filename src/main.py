import logging
from scraper import Scraper
from auditor import DataAuditor

logging.basicConfig(level=logging.INFO)

def main() -> None:
    """Run a sample scrape and audit."""
    scraper = Scraper()
    url = "https://example.com"
    print(f"Scraping {url}...")
    data = scraper.scrape(url)
    print(f"Status code: {data.get('status_code')}")
    print(f"Title: {data.get('title')}")
    print(f"Content length: {len(data.get('content', ''))}")

    auditor = DataAuditor()
    required_fields = ["url", "status_code", "title", "content"]
    type_map = {
        "url": str,
        "status_code": int,
        "title": str,
        "content": str,
    }
    report = auditor.audit(data, required_fields, type_map)
    print("\nAudit report:")
    print(f"  Missing fields: {report['missing_fields']}")
    print(f"  Type errors: {report['type_errors']}")
    print(f"  Passed: {report['passed']}")

if __name__ == "__main__":
    main()
