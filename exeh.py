import json 
import os
from design import Book, Members

class LibraryValidator:
    """Handles exceptions and data validation for raw input fields."""
    @staticmethod
    def get_validated_rating(prompt="Enter rating (0.0 to 5.0): "):
        while True:
            try:
                val = float(input(prompt))
                if 0.0 <= val <= 5.0:
                    return val
                print("[Validation Error] Rating out of bounds! Must be between 0.0 and 5.0.")
            except ValueError:
                print("[Type Error] Invalid numerical string format. Please try again.")

    @staticmethod
    def get_validated_year(prompt="Enter publication year: "):
        while True:
            try:
                year_str = input(prompt).strip()
                if not year_str.isdigit() or len(year_str) != 4:
                    raise ValueError("Year must be a valid 4-digit positive integer.")
                return int(year_str)
            except ValueError as e:
                print(f"[Validation Error] {e}")



