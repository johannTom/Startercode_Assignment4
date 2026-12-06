from drivers.booking_driver import BookingDriver


def test_customer_books_two_tickets():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", seats=20)
    driver.create_customer("John", age=25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_succeeded() is True
    assert driver.tickets_booked() == 2
    assert driver.remaining_seats() == 18


def test_customer_aged_13_can_book_the_last_two_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", seats=2)
    driver.create_customer("John", age=13)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_succeeded() is True
    assert driver.tickets_booked() == 2
    assert driver.remaining_seats() == 0


def test_customer_under_13_cannot_book():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", seats=20)
    driver.create_customer("John", age=12)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Customer does not meet age requirement"
    assert driver.tickets_booked() == 0
    assert driver.remaining_seats() == 20


def test_customer_cannot_book_zero_tickets():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", seats=20)
    driver.create_customer("John", age=25)

    # When
    driver.book_tickets(0)

    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.tickets_booked() == 0
    assert driver.remaining_seats() == 20


def test_customer_cannot_book_more_tickets_than_available_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", seats=2)
    driver.create_customer("John", age=25)

    # When
    driver.book_tickets(3)

    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Not enough seats available"
    assert driver.tickets_booked() == 0
    assert driver.remaining_seats() == 2


def test_customer_cannot_book_a_sold_out_movie():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", seats=0)
    driver.create_customer("John", age=25)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_succeeded() is False
    assert driver.booking_message() == "Movie sold out"
    assert driver.tickets_booked() == 0
    assert driver.remaining_seats() == 0
