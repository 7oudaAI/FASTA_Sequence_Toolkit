
from main import (
    read_fasta,
    validate_sequence,
    validate_fasta_records,
    calculate_length,
    count_nucleotides,
    calculate_gc_content,
    calculate_nucleotide_percentage,
    get_reverse,
    get_complement,
    get_reverse_complement,
    find_motif,
    find_sequence_extremes,
    generate_report,
    save_report,
    export_to_csv,
)

# PART 5: TESTING
# ==========================================

# FASTA Reader Test
file_path = "data/sample.fasta"

records = read_fasta(file_path)

print("FASTA FILE CONTENTS")
print("=" * 40)

for record in records:

    print("ID:", record["id"])
    print("Sequence:", record["sequence"])
    print("-" * 40)

################################################
test_records = [
    {"id": "N_Test", "sequence": "ATGCNN"}
]
print(validate_fasta_records(test_records))

print(get_complement("ATGCN"))

print(get_reverse_complement("ATGCN"))




sequence = "ATATATAT"
motif = "ATAT"

print(find_motif(sequence, motif))




# Validation Tests
print(validate_sequence("ATGCGCTA"))
print(validate_sequence("ATGXGCZA"))
print(validate_sequence("NNATGCC"))

# Test Nucleotide N
print(validate_sequence("ATGCN"))
print(validate_sequence("ATGNNCC"))
print(validate_sequence("ATGXGC"))



# Length Test
for record in records:

    length = calculate_length(record["sequence"])

    print("ID:", record["id"])
    print("Length:", length)
    print("-" * 40)


# Nucleotide Count Test
for record in records:

    counts = count_nucleotides(record["sequence"])

    print("ID:", record["id"])
    print("Nucleotide Counts:", counts)
    print("-" * 40)

    print(count_nucleotides("AATGCNN"))


# GC Content Test
print(calculate_gc_content("AATGC"))

for record in records:

    gc = calculate_gc_content(record["sequence"])

    print("ID:", record["id"])
    print("GC Content:", gc, "%")
    print("-" * 40)


# Nucleotide Percentage Test
for record in records:

    percentages = calculate_nucleotide_percentage(record["sequence"])

    print("ID:", record["id"])
    print("Nucleotide Percentages:", percentages)
    print("-" * 40)
    


# Complement Test

for record in records:

    complement = get_complement(record["sequence"])

    print("ID:", record["id"])
    print("Original:", record["sequence"])
    print("Complement:", complement)
    print("-" * 40)


# Reverse Test
print(get_reverse("ATGC"))

# Complement Test
print(get_complement("ATGC"))

# Reverse Complement Test
print(get_reverse_complement("ATGC"))


# Reverse, Complement and Reverse Complement for All Records
for record in records:

    sequence = record["sequence"]

    reverse = get_reverse(sequence)
    complement = get_complement(sequence)
    reverse_complement = get_reverse_complement(sequence)

    print("ID:", record["id"])
    print("Original:", sequence)
    print("Reverse:", reverse)
    print("Complement:", complement)
    print("Reverse Complement:", reverse_complement)
    print("-" * 50)



# Motif Search Test

sequence = "ATGCGATGC"
motif = "ATG"

positions = find_motif(sequence, motif)

print("Positions:", positions)
print("Occurrences:", len(positions))

# Motif Search for All Records

motif = "ATG"

for record in records:

    positions = find_motif(record["sequence"], motif)

    print("ID:", record["id"])
    print("Motif:", motif)
    print("Occurrences:", len(positions))
    print("Positions:", positions)
    print("-" * 40)


# Longest and Shortest Sequence Test

longest, shortest = find_sequence_extremes(records)

print("Longest:", longest["id"])
print("Shortest:", shortest["id"])


# Report Generation Test

report = generate_report(records)

print(report)

# Save Report Test

save_report(report, "output/report.txt")

print("Report saved successfully!")

# Save CSV Test
export_to_csv(records, "output/statistics.csv")

print("CSV file exported successfully!")



# Check FASTA fiel (Test)
errors = validate_fasta_records(records)

if errors:
    print("Validation Errors:")
    for error in errors:
        print(error)
else:
    print("All sequences are valid!")


########## test_invalid.fasta ############
test_file = "data/test_invalid.fasta"

test_records = read_fasta(test_file)

errors = validate_fasta_records(test_records)

print("\nValidation Results:")

if errors:
    for error in errors:
        print(error)
else:
    print("All sequences are valid!")

########## test_empty.fasta ##########
test_file = "data/test_empty.fasta"

test_records = read_fasta(test_file)

errors = validate_fasta_records(test_records)

print("\nValidation Results:")

if errors:
    for error in errors:
        print(error)
else:
    print("All sequences are valid!")


########## test_empty_file.fasta ##########
test_file = "data/test_empty_file.fasta"

test_records = read_fasta(test_file)

print(test_records)
print("Number of sequences:", len(test_records))

##########

test_file = "data/test_empty_file.fasta"

test_records = read_fasta(test_file)

errors = validate_fasta_records(test_records)

print(errors)

# Test file not exist
test_records = read_fasta("data/not_exist.fasta")

if test_records is not None:
    errors = validate_fasta_records(test_records)
    print(errors)
else:
    print("Cannot analyze the file.")



