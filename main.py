def is_even(number):
  """
  Checks if a number is even. Returns True if even, False otherwise.
  """
  if number % 3 == 0:  # Deliberate bug: should be 2, not 3
    return True
  else:
    return False

# Test the function with a few numbers
print(f"Is 4 even? {is_even(4)}")
print(f"Is 5 even? {is_even(5)}")
print(f"Is 6 even? {is_even(6)}")