from url_manager import URLShortener


def print_menu():
    print("\n" + "=" * 45)
    print("🔗 URL SHORTENER TOOL (CLI)")
    print("=" * 45)
    print("1. Shorten a new URL")
    print("2. Retrieve original URL")
    print("3. List all shortened URLs")
    print("4. Delete a short URL")
    print("5. Exit")
    print("=" * 45)


def main():
    shortener = URLShortener()

    while True:
        print_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            long_url = input("\nEnter long URL: ").strip()
            slug, msg = shortener.shorten_url(long_url)
            print(msg)
            if slug:
                print(f"Short Code: {slug}")
                print(f"Short URL: http://short.ly/{slug}")

        elif choice == "2":
            slug = input("\nEnter short code: ").strip()
            url, msg = shortener.retrieve_url(slug)
            print(msg)
            if url:
                print("Original URL:", url)

        elif choice == "3":
            data = shortener.list_all()
            if not data:
                print("\n📭 No URLs stored yet.")
            else:
                print("\n📌 Stored URLs:")
                for slug, url in data.items():
                    print(f"{slug}  -->  {url}")

        elif choice == "4":
            slug = input("\nEnter short code to delete: ").strip()
            success, msg = shortener.delete_slug(slug)
            print(msg)

        elif choice == "5":
            print("\n👋 Exiting... Thank you!")
            break

        else:
            print("\n❌ Invalid choice! Please enter 1 to 5.")


if __name__ == "__main__":
    main()
