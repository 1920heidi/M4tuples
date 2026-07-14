# ─────────────────────────────────────────────────────────────
# Tuples Lab — Practice
# Author: Heidi Jeruto | Moringa School — Module 4
# ─────────────────────────────────────────────────────────────
# A tuple is an immutable, ordered collection — once made, it can't change.


# SKILL 1: Create tuples with given values
favourite_colours = ("red", "green", "blue")        # strings
location = (-1.2921, 36.8219)                        # coordinate (Nairobi)
rgb_teal = (0, 128, 128)                             # RGB colour code
student_record = ("Heidi Jeruto", "Moringa", 2026)   # mixed record

single_item = ("Nairobi",)   # one-item tuple NEEDS a trailing comma
not_a_tuple = ("Nairobi")    # no comma = just a string


# SKILL 2: Print elements in a tuple
print("Whole tuple      =>", favourite_colours)
print("First element    =>", favourite_colours[0])      # index 0
print("Last element     =>", favourite_colours[-1])     # from the end
print("A slice [0:2]    =>", favourite_colours[0:2])    # a sub-tuple

for colour in favourite_colours:                        # loop through all
    print("Looping colour   =>", colour)


# SKILL 3: Tuple methods — count() and index()
scores = (90, 85, 90, 70, 90, 60)

print("count(90)        =>", scores.count(90))   # how many 90s
print("index(85)        =>", scores.index(85))   # position of 85
print("index(90)        =>", scores.index(90))   # FIRST match only


# SKILL 4: Check for the presence of an element
print("'red' in colours   =>", "red" in favourite_colours)        # True
print("'pink' in colours  =>", "pink" in favourite_colours)       # False
print("'pink' NOT in it    =>", "pink" not in favourite_colours)  # True


# SKILL 5: Implement tuples into functions
def min_max(numbers):
    """Return (min, max) as a tuple."""
    return (min(numbers), max(numbers))


def describe_colour(rgb):
    """Describe an RGB tuple."""
    red, green, blue = rgb   # unpacking
    return "R=" + str(red) + ", G=" + str(green) + ", B=" + str(blue)


def count_occurrences(data, target):
    """Count a value using a tuple method."""
    return data.count(target)


if __name__ == "__main__":
    low, high = min_max(scores)                       # unpack returned tuple
    print("min_max(scores)       =>", (low, high))
    print("describe_colour(teal) =>", describe_colour(rgb_teal))
    print("count_occurrences(90) =>", count_occurrences(scores, 90))
