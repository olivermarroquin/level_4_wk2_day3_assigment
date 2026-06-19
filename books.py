
books = [
    {"id": 1, "title": "The Hobbit", "author": "J.R.R. Tolkien", "available": True},
    {"id": 2, "title": "Dune", "author": "Frank Herbert", "available": True},
    {"id": 3, "title": "1984", "author": "George Orwell", "available": False},
]


def get_next_id():
    if len(books) == 0:
        return 1
    return max(book["id"] for book in books) + 1
