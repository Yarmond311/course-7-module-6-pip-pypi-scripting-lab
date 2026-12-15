from datetime import datetime
import requests


def fetch_data():
    """Fetches sample post data from a public API."""
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
    if response.status_code == 200:
        return response.json()
    return {}


def generate_log(log_data):
    """Writes a list of log entries to a date-stamped file and returns the filename."""
    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    return filename


if __name__ == "__main__":
    entries = ["User logged in", "User updated profile", "Report exported"]
    post = fetch_data()
    post_title = post.get("title", "No title found")
    print("Fetched Post Title:", post_title)

    entries.append(f"Fetched Post Title: {post_title}")
    output_file = generate_log(entries)
    print(f"Log written to {output_file}")
