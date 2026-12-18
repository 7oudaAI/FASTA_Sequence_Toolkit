
from main import (
    read_fasta, validate_sequence, validate_fasta_records,
    calculate_length, count_nucleotides, calculate_gc_content,
    calculate_nucleotide_percentage, get_reverse, get_complement,
    get_reverse_complement, find_motif, find_sequence_extremes,
    generate_report, save_report, export_to_csv,
)


def show_section(title):
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)


def test_fasta_reader():
    show_section("1. FASTA Reader Test")
    records = read_fasta("data/sample.fasta")
    if records is None:
        print("Could not load sample FASTA file.")
        return None
    for record in records:
        print("ID:", record["id"])
        print("Sequence:", record["sequence"])
        print("-" * 40)
    return records


def test_validation(records):
    show_section("2. Sequence Validation Tests")
    for sequence in ["ATGCGCTA", "ATGXGCZA", "NNATGCC", "ATGCN"]:
        print(sequence, "=>", validate_sequence(sequence))
    print("\nFASTA records validation:", validate_fasta_records(records))

    for path in ["data/test_invalid.fasta", "data/test_empty.fasta", "data/test_empty_file.fasta"]:
        print("\nTesting file:", path)
        test_records = read_fasta(path)
        if test_records is None:
            print("Cannot analyze the file.")
        else:
            print("Validation errors:", validate_fasta_records(test_records))


def test_statistics(records):
    show_section("3. Sequence Statistics Tests")
    for record in records:
        sequence = record["sequence"]
        print("ID:", record["id"])
        print("Length:", calculate_length(sequence))
        print("Nucleotide counts:", count_nucleotides(sequence))
        print("GC content:", calculate_gc_content(sequence), "%")
        print("Nucleotide percentages:", calculate_nucleotide_percentage(sequence))
        print("-" * 40)
    print("Additional count test:", count_nucleotides("AATGCNN"))
    print("Additional GC test:", calculate_gc_content("AATGC"))


def test_sequence_operations(records):
    show_section("4. Reverse, Complement, and Reverse Complement Tests")
    for record in records:
        sequence = record["sequence"]
        print("ID:", record["id"])
        print("Original:", sequence)
        print("Reverse:", get_reverse(sequence))
        print("Complement:", get_complement(sequence))
        print("Reverse complement:", get_reverse_complement(sequence))
        print("-" * 40)
    print("Individual ATGC examples:")
    print("Reverse:", get_reverse("ATGC"))
    print("Complement:", get_complement("ATGC"))
    print("Reverse complement:", get_reverse_complement("ATGC"))
    print("N complement:", get_complement("ATGCN"))
    print("N reverse complement:", get_reverse_complement("ATGCN"))


def test_motif_search(records):
    show_section("5. Motif Search Tests")
    print("Example:", find_motif("ATATATAT", "ATAT"))
    motif = "ATG"
    for record in records:
        print("ID:", record["id"], "Motif:", motif)
        print("Result:", find_motif(record["sequence"], motif))


def test_extremes(records):
    show_section("6. Longest and Shortest Sequence Test")
    longest, shortest = find_sequence_extremes(records)
    print("Longest:", longest["id"], "Length:", calculate_length(longest["sequence"]))
    print("Shortest:", shortest["id"], "Length:", calculate_length(shortest["sequence"]))


def test_reports(records):
    show_section("7. Report and Export Tests")
    report = generate_report(records)
    print(report)
    save_report(report, "output/manual_test_report.txt")
    export_to_csv(records, "output/manual_test_statistics.csv")
    print("Manual TXT and CSV reports saved in output/.")


def test_missing_file():
    show_section("8. Missing File Test")
    records = read_fasta("data/not_exist.fasta")
    print("Missing-file handling works." if records is None else records)


def main():
    records = test_fasta_reader()
    if not records:
        return
    test_validation(records)
    test_statistics(records)
    test_sequence_operations(records)
    test_motif_search(records)
    test_extremes(records)
    test_reports(records)
    test_missing_file()
    print("\nManual test run completed.")


if __name__ == "__main__":
    main()
