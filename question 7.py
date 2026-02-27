def longest_word_al(filename):
    """
    This function receives a text filename.
    It searches for the longest word that ends with "al"
    and returns that word.
    """

    # Open file in read mode
    f = open(filename, "r")

    longest = ""  # store longest word found

    # Read file line by line
    for line in f:

        # Split line into words
        words = line.split()

        # Check each word
        for word in words:

            # Check if word ends with "al"
            if len(word) >= 2 and word[-2:] == "al":

                # If it is longer than current longest
                if len(word) > len(longest):
                    longest = word

    f.close()  # close file

    return longest