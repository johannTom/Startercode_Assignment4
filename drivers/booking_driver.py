from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    """Let acceptance tests set up a booking and check its outcome."""

    def __init__(self):
        self.system = BookingSystem()

    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    def booking_succeeded(self):
        return self.result["success"]

    def booking_message(self):
        return self.result["message"]

    def tickets_booked(self):
        return self.result.get("tickets", 0)

    def remaining_seats(self):
        return self.movie.available_seats
