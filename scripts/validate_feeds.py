#!/usr/bin/env python3
"""
RSS Feed Validator

Checks all RSS feeds in feeds.opml to ensure they're:
1. Accessible (HTTP 200)
2. Valid XML
3. Actually RSS/Atom feeds
4. Recently updated (within last 6 months)

Usage:
    python validate_feeds.py

Requirements:
    pip install feedparser requests
"""

import feedparser
import requests
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
import sys

class FeedValidator:
    """Validate RSS feeds from OPML file."""
    
    def __init__(self, opml_file: str = "feeds.opml"):
        self.opml_file = opml_file
        self.feeds: List[Dict] = []
        self.results = {
            'total': 0,
            'valid': 0,
            'broken': 0,
            'stale': 0,
            'errors': []
        }
    
    def parse_opml(self) -> List[Dict]:
        """Extract feed URLs from OPML file."""
        try:
            tree = ET.parse(self.opml_file)
            root = tree.getroot()
            
            feeds = []
            for outline in root.findall('.//outline[@type="rss"]'):
                feed = {
                    'title': outline.get('title', 'Unknown'),
                    'url': outline.get('xmlUrl', ''),
                    'website': outline.get('htmlUrl', ''),
                    'description': outline.get('description', '')
                }
                if feed['url']:
                    feeds.append(feed)
            
            return feeds
        except Exception as e:
            print(f"❌ Error parsing OPML: {e}")
            sys.exit(1)
    
    def check_feed(self, feed: Dict) -> Tuple[bool, str, datetime]:
        """
        Check if feed is valid and active.
        
        Returns:
            (is_valid, status_message, last_updated)
        """
        url = feed['url']
        
        # Check if URL is accessible
        try:
            response = requests.get(url, timeout=10, headers={
                'User-Agent': 'Feed Validator/1.0 (awesome-data-engineering-feeds)'
            })
            
            if response.status_code != 200:
                return False, f"HTTP {response.status_code}", None
        
        except requests.exceptions.Timeout:
            return False, "Timeout", None
        except requests.exceptions.RequestException as e:
            return False, f"Request failed: {str(e)[:50]}", None
        
        # Parse feed
        try:
            parsed = feedparser.parse(response.content)
            
            if parsed.bozo:  # Feed has parsing errors
                error = parsed.get('bozo_exception', 'Unknown error')
                return False, f"Parse error: {str(error)[:50]}", None
            
            if not parsed.entries:
                return False, "No entries found", None
            
            # Check last update
            if parsed.entries:
                first_entry = parsed.entries[0]
                
                # Try to get published or updated date
                pub_date = None
                if hasattr(first_entry, 'published_parsed') and first_entry.published_parsed:
                    pub_date = datetime(*first_entry.published_parsed[:6])
                elif hasattr(first_entry, 'updated_parsed') and first_entry.updated_parsed:
                    pub_date = datetime(*first_entry.updated_parsed[:6])
                
                if pub_date:
                    # Check if stale (> 6 months old)
                    six_months_ago = datetime.now() - timedelta(days=180)
                    
                    if pub_date < six_months_ago:
                        days_old = (datetime.now() - pub_date).days
                        return True, f"⚠️  Stale ({days_old} days old)", pub_date
                    
                    return True, "✅ Valid", pub_date
                else:
                    return True, "⚠️  No date info", None
            
            return True, "✅ Valid", None
        
        except Exception as e:
            return False, f"Feed parse failed: {str(e)[:50]}", None
    
    def validate_all(self):
        """Validate all feeds and report results."""
        self.feeds = self.parse_opml()
        self.results['total'] = len(self.feeds)
        
        print(f"🔍 Validating {len(self.feeds)} RSS feeds...\n")
        
        broken_feeds = []
        stale_feeds = []
        
        for i, feed in enumerate(self.feeds, 1):
            title = feed['title']
            url = feed['url']
            
            print(f"[{i}/{len(self.feeds)}] Checking: {title}...", end=' ')
            
            is_valid, status, last_updated = self.check_feed(feed)
            
            if not is_valid:
                print(f"❌ {status}")
                self.results['broken'] += 1
                broken_feeds.append({
                    'feed': feed,
                    'status': status
                })
            elif "Stale" in status:
                print(status)
                self.results['stale'] += 1
                stale_feeds.append({
                    'feed': feed,
                    'last_updated': last_updated
                })
            else:
                print(status)
                self.results['valid'] += 1
        
        # Print summary
        print("\n" + "="*70)
        print("📊 VALIDATION SUMMARY")
        print("="*70)
        print(f"Total feeds:   {self.results['total']}")
        print(f"✅ Valid:      {self.results['valid']}")
        print(f"⚠️  Stale:      {self.results['stale']} (no updates in 6+ months)")
        print(f"❌ Broken:     {self.results['broken']}")
        print("="*70)
        
        # Print broken feeds
        if broken_feeds:
            print("\n❌ BROKEN FEEDS:")
            print("-"*70)
            for item in broken_feeds:
                feed = item['feed']
                status = item['status']
                print(f"\n• {feed['title']}")
                print(f"  URL: {feed['url']}")
                print(f"  Status: {status}")
        
        # Print stale feeds
        if stale_feeds:
            print("\n⚠️  STALE FEEDS (Consider removing):")
            print("-"*70)
            for item in stale_feeds:
                feed = item['feed']
                last_updated = item['last_updated']
                days_old = (datetime.now() - last_updated).days if last_updated else 0
                print(f"\n• {feed['title']}")
                print(f"  URL: {feed['url']}")
                if last_updated:
                    print(f"  Last updated: {last_updated.strftime('%Y-%m-%d')} ({days_old} days ago)")
        
        # Exit code
        if broken_feeds:
            print("\n⚠️  Found broken feeds. Please review and update.")
            sys.exit(1)
        else:
            print("\n✅ All feeds are accessible!")
            sys.exit(0)


if __name__ == "__main__":
    validator = FeedValidator("feeds.opml")
    validator.validate_all()
