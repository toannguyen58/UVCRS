"""
Web scrapers for KBB data extraction.
"""
from .kbb_scraper import KBBResearchScraper
from .bodytype_detector import BodyTypeDetector

__all__ = ["KBBResearchScraper", "BodyTypeDetector"]
