from storage import load_data, save_data
from utils import generate_slug, is_valid_url


class URLShortener:
    def __init__(self):
        self.data = load_data()

    def _find_existing_slug(self, long_url):
        """If URL already exists, return its slug."""
        for slug, url in self.data.items():
            if url == long_url:
                return slug
        return None

    def shorten_url(self, long_url):
        """Shorten a long URL and store it."""
        if not is_valid_url(long_url):
            return None, "❌ Invalid URL! Please enter a proper URL (http/https)."

        # Prevent duplicate entry
        existing_slug = self._find_existing_slug(long_url)
        if existing_slug:
            return existing_slug, "⚠️ This URL is already shortened (duplicate avoided)."

        # Generate unique slug
        slug = generate_slug()
        while slug in self.data:
            slug = generate_slug()

        self.data[slug] = long_url
        save_data(self.data)

        return slug, "✅ URL shortened successfully!"

    def retrieve_url(self, slug):
        """Retrieve the original URL using slug."""
        if slug in self.data:
            return self.data[slug], "✅ URL found!"
        return None, "❌ No URL found for this short code."

    def list_all(self):
        """Return all saved URL mappings."""
        return self.data

    def delete_slug(self, slug):
        """Delete a short URL entry."""
        if slug in self.data:
            del self.data[slug]
            save_data(self.data)
            return True, "✅ Deleted successfully!"
        return False, "❌ Short code not found!"
