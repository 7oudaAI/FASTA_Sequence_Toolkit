
# ==========================================
# FASTA SEQUENCE QUALITY AND STATISTICS TOOLKIT
# ==========================================

import csv
import unittest
import os

# ==========================================
# Part 1: FASTA File Reader
# ==========================================

def read_fasta(file_path):

    sequences = []

    current_id = None
    current_sequence = []

    try:
        with open(file_path, "r") as file:

            for line in file:

                line = line.strip()

                if line.startswith(">"):

                    if current_id is not None:

                        sequences.append({
                            "id": current_id,
                            "sequence": "".join(current_sequence)
                        })

                    current_id = line[1:]
                    current_sequence = []

                else:
                    if line:
                        current_sequence.append(line)

            if current_id is not None:

                sequences.append({
                    "id": current_id,
                    "sequence": "".join(current_sequence)
                })

    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        return None

    return sequences


# ==========================================
# PART 2: SEQUENCE VALIDATION
# ==========================================

def validate_sequence(sequence):

    valid_bases = {"A", "T", "G", "C", "N"}

    sequence = sequence.upper()

    for base in sequence:

        if base not in valid_bases:
            return False

    return True


# Check FASTA File
def validate_fasta_records(records):

    errors = []
    if not records:
        return ["FASTA file is empty"]

    for record in records:

        sequence = record["sequence"].upper()

        if not sequence:
            errors.append(
                f"{record['id']}: Empty sequence"
            )

        elif not validate_sequence(sequence):
            invalid_bases = set(sequence) - {"A", "T", "G", "C", "N"}

            errors.append(
                f"{record['id']}: Invalid characters: {invalid_bases}"
            )

    return errors



# ==========================================
# PART 3: SEQUENCE STATISTICS
# ==========================================

def calculate_length(sequence):

    return len(sequence)


def count_nucleotides(sequence):

    sequence = sequence.upper()

    counts = {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C"),
        "N": sequence.count("N")
    }

    return counts



def calculate_gc_content(sequence):

    counts = count_nucleotides(sequence)

    length = calculate_length(sequence)

    gc_count = counts["G"] + counts["C"]

    gc_percentage = (gc_count / length) * 100

    return gc_percentage


def calculate_nucleotide_percentage(sequence):

    counts = count_nucleotides(sequence)

    length = calculate_length(sequence)

    percentages = {}

    for base in counts:

        percentage = (counts[base] / length) * 100

        percentages[base] = percentage

    return percentages


# =========================
# PART: Sequence Operations
# =========================

# Reverse
def get_reverse(sequence):
    return sequence[::-1]

# COMPLEMENT
def get_complement(sequence):

    sequence = sequence.upper()

    complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G",
        "N": "N"
    }

    result = ""

    for base in sequence:
        result += complement[base]

    return result

# Reverse COMPLEMENT
def get_reverse_complement(sequence):

    complement = get_complement(sequence)

    reverse_complement = get_reverse(complement)

    return reverse_complement


  # ==========================================
  # PART: MOTIF SEARCH
  # ==========================================

def find_motif(sequence, motif):

    sequence = sequence.upper()
    motif = motif.upper()

    # Calculate Reverse Complement of motif
    reverse_motif = get_reverse_complement(motif)

    forward_positions = []
    reverse_positions = []

    motif_length = len(motif)

    for i in range(len(sequence) - motif_length + 1):

        current_part = sequence[i:i + motif_length]

        # Search in Forward Strand
        if current_part == motif:
            forward_positions.append(i)

        # Search in Reverse Strand
        if current_part == reverse_motif:
            reverse_positions.append(i)

    return {
        "forward": forward_positions,
        "reverse": reverse_positions,
        "is_palindrome": motif == reverse_motif
    }

# ==========================================
# PART: LONGEST AND SHORTEST SEQUENCE
# ==========================================

def find_sequence_extremes(records):

    longest = max(
        records,
        key=lambda record: calculate_length(record["sequence"])
    )

    shortest = min(
        records,
        key=lambda record: calculate_length(record["sequence"])
    )

    return longest, shortest


# ==========================================
# PART: REPORT GENERATION
# ==========================================

def generate_report(records):

    report = ""

    for record in records:

        sequence = record["sequence"]

        length = calculate_length(sequence)
        counts = count_nucleotides(sequence)
        gc_content = calculate_gc_content(sequence)
        percentages = calculate_nucleotide_percentage(sequence)

        report += "=" * 40 + "\n"
        report += f"Sequence ID: {record['id']}\n"
        report += "=" * 40 + "\n"

        report += f"Sequence: {sequence}\n"
        report += f"Length: {length}\n\n"

        report += "Nucleotide Counts:\n"

        for base in counts:
            report += f"{base}: {counts[base]}\n"

        report += f"\nGC Content: {gc_content:.2f}%\n\n"

        report += "Nucleotide Percentages:\n"

        for base in percentages:
            report += f"{base}: {percentages[base]:.2f}%\n"

        report += "\n"

    return report

# Export to TXT file
def save_report(report, file_path):

    with open(file_path, "w") as file:

        file.write(report)


# Export to CSV file
def export_to_csv(records, file_path):

    with open(file_path, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Sequence ID",
            "Length",
            "A",
            "T",
            "G",
            "C",
            "N",
            "GC Content"
        ])

        for record in records:

            sequence = record["sequence"]

            length = calculate_length(sequence)
            counts = count_nucleotides(sequence)
            gc_content = calculate_gc_content(sequence)

            writer.writerow([
                record["id"],
                length,
                counts["A"],
                counts["T"],
                counts["G"],
                counts["C"],
                counts["N"],
                round(gc_content, 2)
            ])


# ==========================================
# PART 4: MAIN PROGRAM
# ==========================================
def display_records(records):
    print("\nFASTA FILE CONTENTS")
    print("=" * 40)
    for record in records:
        print("ID:", record["id"])
        print("Sequence:", record["sequence"])
        print("-" * 40)


def display_statistics(records):
    for record in records:
        sequence = record["sequence"]
        print("\nID:", record["id"])
        print("Length:", calculate_length(sequence))
        print("Nucleotide Counts:", count_nucleotides(sequence))
        print("GC Content:", round(calculate_gc_content(sequence), 2), "%")
        print("Nucleotide Percentages:", calculate_nucleotide_percentage(sequence))
        print("-" * 40)


def display_sequence_operations(records):
    for record in records:
        sequence = record["sequence"]
        print("\nID:", record["id"])
        print("Original:", sequence)
        print("Reverse:", get_reverse(sequence))
        print("Complement:", get_complement(sequence))
        print("Reverse Complement:", get_reverse_complement(sequence))
        print("-" * 40)


def search_motif_in_records(records):
    motif = input("Enter the motif you want to search for: ").strip().upper()

    if not motif:
        print("Error: Motif cannot be empty.")
        return
    if not validate_sequence(motif):
        print("Error: Motif contains invalid characters.")
        return

    if motif == get_reverse_complement(motif):
        print("Note: This is a Palindromic Motif.")

    for record in records:
        positions = find_motif(record["sequence"], motif)
        if positions["is_palindrome"]:
            total_occurrences = len(set(positions["forward"] + positions["reverse"]))
        else:
            total_occurrences = len(positions["forward"]) + len(positions["reverse"])

        print("\nID:", record["id"])
        print("Motif:", motif)
        print("Total Occurrences:", total_occurrences)
        print("Forward Strand:")
        print("Occurrences:", len(positions["forward"]))
        print("Positions:", positions["forward"])
        print("Reverse Strand:")
        print("Occurrences:", len(positions["reverse"]))
        print("Positions:", positions["reverse"])
        print("-" * 40)


def display_sequence_extremes(records):
    longest, shortest = find_sequence_extremes(records)
    print("\nSEQUENCE EXTREMES")
    print("=" * 40)
    print("Longest Sequence:", longest["id"])
    print("Length:", calculate_length(longest["sequence"]))
    print("Shortest Sequence:", shortest["id"])
    print("Length:", calculate_length(shortest["sequence"]))
    print("=" * 40)


def export_reports(records):
    os.makedirs("output", exist_ok=True)
    report = generate_report(records)
    save_report(report, "output/report.txt")
    export_to_csv(records, "output/statistics.csv")
    print("Reports generated successfully!")
    print("TXT: output/report.txt")
    print("CSV: output/statistics.csv")


def run_all(records):
    display_records(records)
    display_statistics(records)
    display_sequence_operations(records)
    search_motif_in_records(records)
    display_sequence_extremes(records)
    export_reports(records)


def main():
    records = None

    while True:
        print("\n" + "=" * 44)
        print("       FASTA Sequence Toolkit")
        print("=" * 44)
        print("1. Load FASTA File")
        print("2. Validate Sequences")
        print("3. Display Sequence Statistics")
        print("4. Display Sequence Operations")
        print("5. Search for Motif")
        print("6. Find Longest and Shortest Sequences")
        print("7. Export Reports (TXT & CSV)")
        print("8. Run All")
        print("0. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        elif choice == "1":
            file_path = input("Enter FASTA file path: ").strip()
            loaded_records = read_fasta(file_path)
            if loaded_records is None:
                records = None
                continue
            records = loaded_records
            print(f"{len(records)} FASTA record(s) loaded successfully!")

        elif choice in {"2", "3", "4", "5", "6", "7", "8"}:
            if records is None:
                print("Please load a FASTA file first (option 1).")
                continue

            if choice == "2":
                errors = validate_fasta_records(records)
                if errors:
                    print("Validation Errors:")
                    for error in errors:
                        print("-", error)
                else:
                    print("All sequences are valid!")

            else:
                errors = validate_fasta_records(records)
                if errors:
                    print("Cannot perform this operation. The FASTA records contain errors:")
                    for error in errors:
                        print("-", error)
                    continue

                if choice == "3":
                    display_statistics(records)
                elif choice == "4":
                    display_sequence_operations(records)
                elif choice == "5":
                    search_motif_in_records(records)
                elif choice == "6":
                    display_sequence_extremes(records)
                elif choice == "7":
                    export_reports(records)
                elif choice == "8":
                    run_all(records)

        else:
            print("Invalid choice. Please select a number from 0 to 8.")


# ==========================================
# AUTOMATED TESTS
# ==========================================

# AUTO TEST
class TestFastaToolkit(unittest.TestCase):

    # Test 1: Read FASTA file
    def test_read_fasta(self):
        records = read_fasta("data/sample.fasta")

        self.assertIsNotNone(records)
        self.assertEqual(len(records), 4)

    
    # Test 2: Validate correct sequence
    def test_valid_sequence(self):
        self.assertTrue(validate_sequence("ATGCN"))

    
    # Test 3: Detect invalid sequence
    def test_invalid_sequence(self):
        self.assertFalse(validate_sequence("ATGXGC"))

    
    # Test 4: Detect empty FASTA records
    def test_empty_fasta(self):
        records = read_fasta("data/test_empty.fasta")
        errors = validate_fasta_records(records)

        self.assertTrue(len(errors) > 0)
    
    
    # Test 5: Calculate sequence length
    def test_calculate_length(self):
        self.assertEqual(calculate_length("ATGCN"), 5)

    
    # Test 6: Count nucleotides
    def test_count_nucleotides(self):
        expected = {
            "A": 2,
            "T": 1,
            "G": 1,
            "C": 1,
            "N": 2
        }

        self.assertEqual(count_nucleotides("AATGCNN"), expected)

    
    # Test 7: Calculate GC content
    def test_gc_content(self):
        self.assertAlmostEqual(calculate_gc_content("AATGC"), 40.0)

    
    # Test 8: Calculate nucleotide percentages
    def test_nucleotide_percentage(self):
        expected = {
            "A": 28.5714285714,
            "T": 14.2857142857,
            "G": 14.2857142857,
            "C": 14.2857142857,
            "N": 28.5714285714
        }

        result = calculate_nucleotide_percentage("AATGCNN")

        for base in expected:
            self.assertAlmostEqual(result[base], expected[base])
    
    # Test 9: Reverse a sequence
    def test_reverse(self):
        self.assertEqual(get_reverse("ATGC"), "CGTA")

    # Test 10: Get complement of a sequence
    def test_complement(self):
        self.assertEqual(get_complement("ATGC"), "TACG")

    # Test 11: Get reverse complement
    def test_reverse_complement(self):
        self.assertEqual(get_reverse_complement("ATGC"), "GCAT")
    
    
    # Test 12: Reverse lowercase sequence
    def test_reverse_lowercase(self):
        self.assertEqual(get_reverse("atgc"), "cgta")

    # Test 13: Complement lowercase sequence
    def test_complement_lowercase(self):
        self.assertEqual(get_complement("atgc"), "TACG")

    
    # Test 14: Reverse empty sequence
    def test_reverse_empty(self):
        self.assertEqual(get_reverse(""), "")

    # Test 15: Complement empty sequence
    def test_complement_empty(self):
        self.assertEqual(get_complement(""), "")
    
    
    # Test 16: Detect invalid character
    def test_invalid_character(self):
        self.assertFalse(validate_sequence("ATXGC"))

    # Test 17: Accept lowercase sequence
    def test_validate_lowercase(self):
        self.assertTrue(validate_sequence("atgc"))

    # Test 18: Accept N nucleotide
    def test_validate_nucleotide_n(self):
        self.assertTrue(validate_sequence("ATGCN"))

    
    
    # Test 19: Find motif on forward strand
    def test_find_motif_forward(self):
        result = find_motif("ATGCGATG", "ATG")

        self.assertEqual(result["forward"], [0, 5])
        self.assertEqual(result["reverse"], [])
        self.assertFalse(result["is_palindrome"])

    # Test 20: Find motif on reverse strand
    def test_find_motif_reverse(self):
        result = find_motif("CAT", "ATG")

        self.assertEqual(result["forward"], [])
        self.assertEqual(result["reverse"], [0])
        self.assertFalse(result["is_palindrome"])

    # Test 21: Find palindromic motif
    def test_find_motif_palindrome(self):
        result = find_motif("ATATAT", "ATAT")

        self.assertEqual(result["forward"], [0, 2])
        self.assertEqual(result["reverse"], [0, 2])
        self.assertTrue(result["is_palindrome"])

    

    # Test 22: Find longest and shortest sequences
    def test_find_sequence_extremes(self):

        records = [
            {"id": "Seq1", "sequence": "ATGC"},
            {"id": "Seq2", "sequence": "ATGCGCAT"},
            {"id": "Seq3", "sequence": "AT"}
        ]

        longest, shortest = find_sequence_extremes(records)

        self.assertEqual(longest["id"], "Seq2")
        self.assertEqual(shortest["id"], "Seq3")
    
    
    # Test 23: Handle missing FASTA file
    def test_missing_fasta_file(self):
        records = read_fasta("data/non_existing.fasta")

        self.assertIsNone(records)
    

    # Test 24: Detect FASTA record with empty sequence
    def test_empty_sequence_record(self):

        records = [
            {"id": "Sequence_1", "sequence": "ATGC"},
            {"id": "Sequence_2", "sequence": ""},
            {"id": "Sequence_3", "sequence": "GGCTA"}
        ]

        errors = validate_fasta_records(records)

        self.assertTrue(len(errors) > 0)
    

    # Test 25: Detect multiple invalid characters
    def test_multiple_invalid_characters(self):

        records = [
            {"id": "Seq1", "sequence": "ATXGZ"}
        ]

        errors = validate_fasta_records(records)

        self.assertEqual(len(errors), 1)
        self.assertIn("X", errors[0])
        self.assertIn("Z", errors[0])
    

    # Test 26: Export data to CSV
    def test_export_to_csv(self):

        records = [
            {"id": "Seq1", "sequence": "ATGC"},
            {"id": "Seq2", "sequence": "AATT"}
        ]

        test_file = "output/test_statistics.csv"

        export_to_csv(records, test_file)

        with open(test_file, "r") as file:
            reader = list(csv.reader(file))

        # Check CSV header
        self.assertEqual(reader[0][0], "Sequence ID")
        self.assertEqual(reader[0][1], "Length")

        # Check number of rows
        self.assertEqual(len(reader), 3)

        # Check first sequence data
        self.assertEqual(reader[1][0], "Seq1")
        self.assertEqual(reader[1][1], "4")
        self.assertEqual(reader[1][2], "1")
        self.assertEqual(reader[1][3], "1")
        self.assertEqual(reader[1][4], "1")
        self.assertEqual(reader[1][5], "1")
        self.assertEqual(reader[1][6], "0")
        self.assertEqual(reader[1][7], "50.0")
    

    # Test 27: Generate text report
    def test_generate_report(self):

        records = [
            {"id": "Seq1", "sequence": "ATGC"}
        ]

        report = generate_report(records)

        self.assertIn("Sequence ID: Seq1", report)
        self.assertIn("Sequence: ATGC", report)
        self.assertIn("Length: 4", report)
        self.assertIn("GC Content: 50.00%", report)
        self.assertIn("A: 1", report)
        self.assertIn("T: 1", report)
        self.assertIn("G: 1", report)
        self.assertIn("C: 1", report)
    

    # Test 28: Save text report to file
    def test_save_report(self):

        report = "This is a test report."

        test_file = "output/test_report.txt"

        save_report(report, test_file)

        with open(test_file, "r") as file:
            saved_content = file.read()

        self.assertEqual(saved_content, report)
        

if __name__ == "__main__":

    # Run Unit Tests
    unittest.main(argv=["first-arg-ignored"], exit=False)

    # Run Main Program
    main()