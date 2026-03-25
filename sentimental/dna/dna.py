import csv
import sys


def main():

    rows = []
    DNA = []
    tags = []

    with open(sys.argv[1]) as file:
        reader = csv.DictReader(file)
        tags = reader.fieldnames
        DNA_type = dict.fromkeys(tags, '0')
        for row in reader:
            rows.append(row)
            
    with open(sys.argv[2]) as file:
        DNA = file.read()

    for tag in tags:
        i = 0
        c = 0
        while c < len(DNA):
            if tag == DNA[c: c + len(tag)]:
                i += 1
                if i > int(DNA_type[tag]):
                    DNA_type[tag] = str(i)
                c += len(tag) - 1
            else:
                i = 0
            c += 1

    for i in rows:
        DNA_type['name'] = i['name']
        if i == DNA_type:
            print(i['name'])
            return
    print("No match")
        
    return


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1
            
            # If there is no match in the substring
            else:
                break
        
        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in sequence, return longest run found
    return longest_run


main()
