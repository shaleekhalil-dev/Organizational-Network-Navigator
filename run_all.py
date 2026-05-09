import subprocess
scripts = ['main.py', 'data_generator.py', 'network_analyzer.py', 'visualizer.py', 'report_generator.py', 'document_builder.py', 'pdf_converter.py']
for s in scripts: subprocess.run(['python', s])
print("--- PROJECT 9 COMPLETE ---")