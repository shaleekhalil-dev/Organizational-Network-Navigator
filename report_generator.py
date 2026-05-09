def report():
    with open('outputs/ona_report.md', 'w', encoding='utf-8') as f:
        f.write("# ONA Strategic Analysis\nIdentifying connectors for a humanized workplace.")
    print("Markdown Report Ready.")
if __name__ == "__main__": report()