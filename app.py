from flask import Flask, request
from books import books, get_next_id

app = Flask(__name__)


def find_book_by_id(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return None


@app.route("/")
def home():
    return {
        "message": "Welcome to the Bookshelf API!",
        "routes": [
            "GET '/' Returns this welcome message",
            "GET '/books' Returns all books",
            "GET '/books/<int:book_id>' Returns one book by id",
            "GET '/books/search?title=...' Search books by title",
            "POST '/books' Add a new book",
        ],
    }


@app.route("/books")
def get_books():
    return books


@app.route("/books/<int:book_id>")
def get_book_by_id(book_id):
    book = find_book_by_id(book_id)
    if book is None:
        return {"error": "Book not found"}, 404
    return book


@app.route("/books/search")
def search_books():
    search_text = request.args.get("title", "")
    results = []
    for book in books:
        if search_text.lower() in book["title"].lower():
            results.append(book)
    return results


@app.route("/books", methods=["POST"])
def create_book():
    body = request.get_json() or {}

    if "title" not in body:
        return {"error": "Title is a required field"}, 400

    new_book = {
        "id": get_next_id(),
        "title": body["title"],
        "author": body.get("author", "Unknown"),
        "available": True,
    }
    books.append(new_book)
    return new_book, 201
