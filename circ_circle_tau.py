#!/usr/bin/env python3

# Created By: Brandon
# Date: September 26th, 2025
# This program asks the user for the radius, calculates circumference using TAU
# then displays the circumference of a circle

import constants


# Takes input from user
def main():
    radius = float(input("Enter Radius of the Circle: (cm): "))

    # Calculates circumference of circle
    circumference = constants.TAU * radius

    # Displays the circumference of the circle back to the user
    print("")
    print("Circumference = {} (cm)".format(circumference))


# Outputs the function
if __name__ == "__main__":
    main()
